from flask import Blueprint
from modules.forum import forum_controller
from middlewares import auth_middleware

forum_routes = Blueprint("forum", __name__, url_prefix="/forum")


# reading is open to guests
@forum_routes.get("")
def get_forums():
    return forum_controller.get_forums()


@forum_routes.get("/<int:forum_id>")
def get_forum(forum_id):
    return forum_controller.get_forum(forum_id)


@forum_routes.post("")
@auth_middleware.auth
@auth_middleware.active_user_required
def create_forum():
    return forum_controller.create_forum()


@forum_routes.post("/<int:forum_id>/posts")
@auth_middleware.auth
@auth_middleware.active_user_required
def create_post(forum_id):
    return forum_controller.create_post(forum_id)


@forum_routes.delete("/posts/<int:post_id>")
@auth_middleware.auth
@auth_middleware.active_user_required
def delete_post(post_id):
    return forum_controller.delete_post(post_id)
