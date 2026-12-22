from flask import Blueprint
from modules.user import user_controller
from middlewares import auth_middleware

user_routes = Blueprint("user", __name__, url_prefix="/users")


# Get all users
@user_routes.get("")
def get_users():
    return user_controller.get_users()


# Create a user
@user_routes.post("")
def create_user():
    return user_controller.create_user()


# U8: Get your own profile (authentication required)
@user_routes.get("/me/profile")
@auth_middleware.auth(allow_suspended=True)
def get_profile():
    return user_controller.get_user()


# U3: Get another user's public profile
@user_routes.get("/<int:user_id>/profile")
def get_user_profile(user_id):
    return user_controller.get_user_profile(user_id)
