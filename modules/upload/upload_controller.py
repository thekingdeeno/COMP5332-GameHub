from helpers.utils import api_response
from modules.upload import upload_service


def request_upload_token(
    user_id: int,
    folder: str | None,
    resource_type: str | None,
    public_id: str | None,
    tags: list[str] | None,
):
    return api_response(
        upload_service.request_upload_token(
            {
                "folder": folder,
                "resource_type": resource_type,
                "public_id": public_id,
                "tags": tags,
            },
            user_id,
        )
    )


def request_upload_tokens(user_id: int, uploads: list[dict]):
    return api_response(
        upload_service.request_upload_tokens(
            [
                {
                    "folder": u.get("folder"),
                    "resource_type": u.get("resourceType"),
                    "public_id": u.get("publicId"),
                    "tags": u.get("tags"),
                }
                for u in uploads
            ],
            user_id,
        )
    )


def confirm_upload(user_id: int, uploads: list[dict]):
    return api_response(upload_service.confirm_upload(uploads, user_id))
