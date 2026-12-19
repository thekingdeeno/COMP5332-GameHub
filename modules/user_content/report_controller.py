from flask import request, g
from helpers.utils import api_response
from modules.user_content import report_service


def create_report():
    reporter_id = g.user_id
    body = request.get_json()

    if not body:
        return api_response({
            "status": False,
            "message": "Request body is required."
        })

    data = report_service.create_report(
        reporter_id=reporter_id,
        target_type=body.get("target_type"),
        target_id=body.get("target_id"),
        reason=body.get("reason")
    )

    return api_response(data)