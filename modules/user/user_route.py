from flask import Blueprint, request
from modules.user import user_controller
from middlewares import auth_middleware

LOG_PREFIX = "[USER_ROUTE]"

user_routes = Blueprint("user", __name__, url_prefix="/users")


# Get all users
@user_routes.get("")
def get_users():
    return user_controller.get_users()


# Create a user
@user_routes.post("")
def create_user():
    body = request.get_json(silent=True) or {}
    print(
        f"{LOG_PREFIX} POST /users username={body.get('username')!r} "
        f"email={body.get('email')!r} fields={sorted(body)}"
    )

    result, status_code = user_controller.create_user()

    print(f"{LOG_PREFIX} POST /users -> {status_code} {result.get('error') or 'ok'}: {result.get('message')}")
    return result, status_code


# U8: Get your own profile (authentication required)
@user_routes.get("/me/profile")
@auth_middleware.auth(allow_suspended=True)
def get_profile():
    return user_controller.get_user()


# U3: Get another user's public profile
@user_routes.get("/<int:user_id>/profile")
def get_user_profile(user_id):
    return user_controller.get_user_profile(user_id)


# Find a player by exact username (e.g. when searching for friends)
@user_routes.get("/by-username/<username>")
def get_user_by_username(username):
    return user_controller.get_user_by_username(username)
