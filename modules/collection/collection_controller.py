from helpers.utils import api_response
from modules.collection import collection_service


def get_my_collection(user_id):
    return api_response(collection_service.get_my_collection(user_id))


def get_public_collection(user_id):
    return api_response(collection_service.get_public_collection(user_id))


def add_to_collection(user_id, game_id, status):
    return api_response(collection_service.add_to_collection(user_id, game_id, status))


def update_status(user_id, game_id, status):
    return api_response(collection_service.update_status(user_id, game_id, status))


def remove_from_collection(user_id, game_id):
    return api_response(collection_service.remove_from_collection(user_id, game_id))
