from flask import request, g
from modules.user import user_service
from helpers.utils import api_response

def get_users():
    data = user_service.get_users()
    return api_response(data)

def create_user():
    body = request.get_json()
    data = user_service.create_user(body)
    return api_response(data)


def get_user():
    user_id = g.user_id
    req_user = request.view_args.get('user_id')
    if req_user:
        user_id = req_user
    data = user_service.get_user(user_id)
    return api_response(data)


def get_user_profile(user_id):
    data = user_service.get_public_profile(user_id)
    return api_response(data)


def get_user_by_username(username):
    data = user_service.get_user_by_username(username)
    return api_response(data)
