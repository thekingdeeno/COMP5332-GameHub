import time
from datetime import datetime, timezone

import cloudinary.utils

from helpers.config import cloudinary_config
from helpers.utils import success_response, error_response
from repository import profile_repo, upload_repo

LOG_PREFIX = "[UPLOAD_SERVICE]"
ROOT_FOLDER = "game-hub"
PROFILE_FOLDERS = ("avatar", "game", "post")
RESOURCE_TYPES = ("image", "video", "raw")
REQUIRED_UPLOAD_FIELDS = ("category", "url", "path")
RECORD_FIELDS = (
    "category",
    "url",
    "path",
    "file_type",
    "file_format",
    "file_name",
)


def _cloudinary_url_prefix() -> str:
    return f"https://res.cloudinary.com/{cloudinary_config.get('cloud_name')}/"


def _build_upload_token(params: dict, user_id: int | None = None) -> dict:
    if not all(
        cloudinary_config.get(key) for key in ("cloud_name", "api_key", "api_secret")
    ):
        raise RuntimeError("Cloudinary config is incomplete")

    folder = params.get("folder")
    resource_type = params.get("resource_type") or "image"
    if resource_type not in RESOURCE_TYPES:
        raise ValueError(f"resourceType must be one of: {', '.join(RESOURCE_TYPES)}")

    payload = {
        "timestamp": int(time.time()),
        "folder": f"{ROOT_FOLDER}/{folder or 'uploads'}",
    }

    if folder in PROFILE_FOLDERS:
        payload["public_id"] = f"{user_id}_{folder}"

    signature = cloudinary.utils.api_sign_request(
        payload, cloudinary_config["api_secret"]
    )

    return {
        "signature": signature,
        "payload": payload,
        "apiKey": cloudinary_config["api_key"],
        "cloudName": cloudinary_config["cloud_name"],
        "uploadUrl": f"https://api.cloudinary.com/v1_1/{cloudinary_config['cloud_name']}/{resource_type}/upload",
    }


def request_upload_token(params: dict, user_id: int | None = None):
    try:
        token = _build_upload_token(params, user_id)
        return success_response(token, "Upload token created")
    except ValueError as e:
        return error_response("invalid_params", str(e), 400)
    except Exception as e:
        print(f"{LOG_PREFIX} request_upload_token: {e}")
        return error_response(
            "internal_error", f"Failed to create upload token: {e}", 500
        )


def request_upload_tokens(params_list: list[dict], user_id: int | None = None):
    try:
        tokens = [_build_upload_token(params, user_id) for params in params_list]
        return success_response(tokens, "Upload tokens created")
    except ValueError as e:
        return error_response("invalid_params", str(e), 400)
    except Exception as e:
        print(f"{LOG_PREFIX} request_upload_tokens: {e}")
        return error_response(
            "internal_error", f"Failed to create upload tokens: {e}", 500
        )


def confirm_upload(uploads: list[dict], user_id: int):
    try:
        for upload in uploads:
            missing = [f for f in REQUIRED_UPLOAD_FIELDS if not upload.get(f)]
            if missing:
                return error_response(
                    "missing_fields",
                    f"Each upload requires: {', '.join(REQUIRED_UPLOAD_FIELDS)}",
                    400,
                    missing[0],
                )

            # The URL is rendered in <img> tags, so it must be one of our own
            # Cloudinary assets and not an arbitrary address
            if not str(upload["url"]).startswith(_cloudinary_url_prefix()):
                return error_response(
                    "invalid_url",
                    "Upload url must be a Cloudinary asset url",
                    400,
                    "url",
                )

            # Fixed-ID uploads must be the asset the token issued for this user
            category = upload["category"]
            if category in PROFILE_FOLDERS:
                expected = f"{ROOT_FOLDER}/{category}/{user_id}_{category}"
                if upload["path"] != expected:
                    return error_response(
                        "invalid_path",
                        "Upload path does not match this user",
                        403,
                        "path",
                    )

        results = []
        for upload in uploads:
            category = upload["category"]
            record = {f: upload.get(f) for f in RECORD_FIELDS}
            updated = 0

            # Fixed-ID uploads reuse the same public_id on every re-upload, so
            # replace the existing record (the URL's version changes) instead
            # of adding a duplicate row
            if category in PROFILE_FOLDERS:
                now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
                updated = upload_repo.update_upload(
                    user_id, category, {**record, "updated_at": now}
                )

            if not updated:
                upload_repo.record_upload({**record, "uploader_id": user_id})

            # A confirmed avatar becomes the user's profile picture
            if category == "avatar":
                profile_repo.set_avatar_url(user_id, record["url"])

            results.append(
                {
                    "status": True,
                    "message": "Upload record created successfully",
                    "user_id": user_id,
                    "category": category,
                }
            )

        return success_response(results, "Upload records created successfully", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} confirm_upload: {e}")
        return error_response(
            "internal_error", f"Failed to create upload record: {e}", 500
        )
