from flask import Blueprint
from modules.moderation import moderation_controller
from middlewares import auth_middleware

moderation_routes = Blueprint(
    "moderation",
    __name__,
    url_prefix="/moderation"
)


@moderation_routes.get("/reports/pending")
@auth_middleware.auth
@auth_middleware.moderator_required
def get_pending_reports():
    return moderation_controller.get_pending_reports()


@moderation_routes.post("/actions")
@auth_middleware.auth
@auth_middleware.moderator_required
def create_moderation_action():
    return moderation_controller.create_moderation_action()