from flask import g, request
from helpers.utils import api_response
from modules.friendship import friendship_service

# g is a temp storage object thats used for 1 request, for authentication


def get_friends(friend_id: int):
    # users can only view their own friends list
    if friend_id != g.user_id:
        return api_response(
            {
                "error": "forbidden",
                "status": 403,
                "message": "You can only view your own friends list!",
                "field": "UserID",
                "statusCode": 403,
            }
        )
    return api_response(friendship_service.get_friends(friend_id))


def send_request(other_userid: int):
    return api_response(friendship_service.send_request(g.user_id, other_userid))


def accept_request(other_userid: int):
    return api_response(friendship_service.accept_request(g.user_id, other_userid))


def get_messages(other_userid: int):
    return api_response(friendship_service.get_messages(g.user_id, other_userid))


def send_message(other_userid: int):
    body = request.get_json(silent=True) or {}
    content = body.get("content")
    return api_response(
        friendship_service.send_message(g.user_id, other_userid, content)
    )
