from flask import request, g
from modules.forum import forum_service
from helpers.utils import api_response


def get_body() -> dict:
    body = request.get_json(silent=True)
    return body if isinstance(body, dict) else {}


def get_cursor():
    return request.args.get("cursor", type=int)


def get_forums():
    return api_response(forum_service.get_forums(get_cursor()))


def get_forum(forum_id):
    return api_response(forum_service.get_forum(forum_id, get_cursor()))


def create_forum():
    return api_response(forum_service.create_forum(g.user_id, get_body()))


def create_post(forum_id):
    return api_response(forum_service.create_post(g.user_id, forum_id, get_body()))


def delete_post(post_id):
    return api_response(forum_service.delete_post(g.user_id, post_id))
