from flask import Blueprint
from modules.game import game_controller
from middlewares import auth_middleware, mod_middleware

game_routes = Blueprint("game", __name__, url_prefix="/games")

@game_routes.get("")
def get_games():
    return game_controller.get_games()

# Only moderators can add games
@game_routes.post("")
@auth_middleware.auth()
@mod_middleware.verify
def create_game():
    return game_controller.create_game()

@game_routes.get("/<int:game_id>")
def get_game(game_id):
    return game_controller.get_game(game_id)