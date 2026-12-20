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


def get_my_profile():
    user_id = g.user_id
    data = user_service.get_my_profile(user_id)
    return api_response(data)


def get_user_profile(user_id):
    data = user_service.get_public_profile(user_id)
    return api_response(data)
