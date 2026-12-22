from flask import request
from modules.game import game_service
from helpers.utils import api_response


def get_games():
    return api_response(game_service.get_games())


def create_game():
    body = request.get_json(silent=True) or {}
    return api_response(game_service.add_release(body))


def get_game(game_id):
    return api_response(game_service.get_game_by_id(game_id))
