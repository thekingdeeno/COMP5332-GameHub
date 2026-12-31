from flask import request, g
from helpers.utils import api_response
from modules.moderation import moderation_service


def get_pending_reports():
    data = moderation_service.get_pending_reports()
    return api_response(data)


def create_moderation_action():
    body = request.get_json()

    if not body:
        return api_response({
            "status": False,
            "message": "Request body is required."
        })

    data = moderation_service.create_moderation_action(
        moderator_id=g.user_id,
        action_type=body.get("action_type"),
        reason=body.get("reason"),
        report_id=body.get("report_id"),
        target_user_id=body.get("target_user_id")
    )

    return api_response(data)


def update_user_role(username):
    body = request.get_json(silent=True)

    if not body:
        return api_response({
            "status": False,
            "message": "Request body is required.",
            "error": "missing_body",
            "statusCode": 400
        })

    data = moderation_service.update_user_role(
        moderator_id=g.user_id,
        username=username,
        new_role=body.get("role"),
        reason=body.get("reason")
    )

    return api_response(data)
