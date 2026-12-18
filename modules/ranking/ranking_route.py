from flask import Blueprint
from modules.ranking import ranking_controller


ranking_routes = Blueprint("ranking", __name__, url_prefix="/api/game")


@ranking_routes.get("/<int:game_id>/rankings")
def get_rankings(game_id):
    return ranking_controller.get_rankings(game_id)