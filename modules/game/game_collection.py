from flask import request, g
from game_service import game_service
from helpers.utils import api_response

def get_games():
    data = game_service.get_games()
    return api_response(data)

def get_genres():
    data = game_service.get_genres()
    return api_response(data)

def get_game_by_producer(producer_id):
    data = game_service.get_game_by_producer(producer_id)
    return api_response(data)

def get_game_by_publisher(publisher_id):
    data = game_service.get_game_by_publisher(publisher_id)
    return api_response(data)

def get_game_price(game_id):
    data = game_service.get_game_price(game_id)
    if data:
        return api_response(data)
    else:
        return api_response(success=False, message="Game price not found."), 404

def get_game_by_id(game_id):
    data = game_service.get_game_by_id(game_id)
    if data:
        return api_response(data)
    else:
        return api_response(success=False, message="Game not found."), 404