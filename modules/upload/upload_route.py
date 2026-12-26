from flask import Blueprint, request, g
from helpers.utils import api_response, error_response
from modules.upload import upload_controller
from middlewares import auth_middleware

upload_routes = Blueprint("upload", __name__, url_prefix="/upload")


def _get_uploads_list():
    data = request.get_json(silent=True) or {}
    uploads = data.get("uploads")
    if not isinstance(uploads, list) or not uploads:
        return None
    if not all(isinstance(u, dict) for u in uploads):
        return None
    return uploads


@upload_routes.post("/token")
@auth_middleware.auth()
def request_upload_token():
    data = request.get_json(silent=True) or {}
    return upload_controller.request_upload_token(
        int(g.user_id),
        data.get("folder"),
        data.get("resourceType"),
        data.get("publicId"),
        data.get("tags"),
    )


@upload_routes.post("/tokens")
@auth_middleware.auth()
def request_upload_tokens():
    uploads = _get_uploads_list()
    if uploads is None:
        return api_response(
            error_response(
                "missing_fields", "uploads must be a non-empty list", 400, "uploads"
            )
        )
    return upload_controller.request_upload_tokens(int(g.user_id), uploads)


@upload_routes.post("/confirm")
@auth_middleware.auth()
def confirm_upload():
    uploads = _get_uploads_list()
    if uploads is None:
        return api_response(
            error_response(
                "missing_fields", "uploads must be a non-empty list", 400, "uploads"
            )
        )
    return upload_controller.confirm_upload(int(g.user_id), uploads)
