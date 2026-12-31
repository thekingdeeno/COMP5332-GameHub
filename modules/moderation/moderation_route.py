from flask import Blueprint
from modules.moderation import moderation_controller
from middlewares import auth_middleware, mod_middleware

moderation_routes = Blueprint(
    "moderation",
    __name__,
    url_prefix="/moderation"
)


@moderation_routes.get("/reports/pending")
@auth_middleware.auth()
@mod_middleware.verify
def get_pending_reports():
    return moderation_controller.get_pending_reports()


@moderation_routes.post("/actions")
@auth_middleware.auth()
@mod_middleware.verify
def create_moderation_action():
    return moderation_controller.create_moderation_action()


# Make a player a moderator ({"role": "moderator"}) or return them to a
# normal user ({"role": "user"}). Optional: {"reason": "..."}
@moderation_routes.patch("/users/<username>/role")
@auth_middleware.auth()
@mod_middleware.verify
def update_user_role(username):
    return moderation_controller.update_user_role(username)
