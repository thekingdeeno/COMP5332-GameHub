from helpers.utils import api_response
from modules.ranking import ranking_service


def get_rankings(game_id):
    return api_response(ranking_service.get_rankings(game_id))
