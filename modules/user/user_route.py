from flask import Blueprint
from modules.user import user_controller

user_routes = Blueprint("user", __name__, url_prefix="/user")

@user_routes.get("users")
def get_users():
    return user_controller.get_users()