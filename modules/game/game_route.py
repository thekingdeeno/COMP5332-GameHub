from flask import Blueprint
from modules.game import game_controller

game_routes = Blueprint("game", __name__, url_prefix="/games")

@game_routes.get("")
def get_games():
    return game_controller.get_games()

@game_routes.post("")
def create_game():
    return game_controller.create_game()

@game_routes.get("/<int:game_id>")
def get_game(game_id):
    return game_controller.get_game(game_id)