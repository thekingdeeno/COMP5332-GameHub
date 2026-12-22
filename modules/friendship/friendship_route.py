from flask import Blueprint
from modules.friendship import friendship_controller
from middlewares import auth_middleware

friendship_routes = Blueprint("friendship", __name__, url_prefix="/api/friendship")

# reminder... we probably need to cleanup this and similar endpoints later since we already get the user id from the middleware
@friendship_routes.get("/<int:friend_id>")
@auth_middleware.auth(allow_suspended=True)
def get_friends(friend_id):
    return friendship_controller.get_friends(friend_id)


@friendship_routes.post("/<int:other_userid>")
@auth_middleware.auth()
def send_request(other_userid):
    return friendship_controller.send_request(other_userid)


@friendship_routes.put("/<int:other_userid>")
@auth_middleware.auth()
def accept_request(other_userid):
    return friendship_controller.accept_request(other_userid)


@friendship_routes.get("/<int:other_userid>/messages")
@auth_middleware.auth(allow_suspended=True)
def get_messages(other_userid):
    return friendship_controller.get_messages(other_userid)


@friendship_routes.post("/<int:other_userid>/messages")
@auth_middleware.auth()
def send_message(other_userid):
    return friendship_controller.send_message(other_userid)
