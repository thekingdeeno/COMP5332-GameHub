from helpers.utils import success_response, error_response
from repository import ranking_repo

LOG_PREFIX = "[RANKING_SERVICE]"


def get_rankings(game_id):
    try:
        game = ranking_repo.get_game(game_id) if game_id > 0 else None

        if game is None:
            return error_response(
                "invalid_gameid", "game has not been found", 404, "GameID"
            )

        rankings = ranking_repo.get_rankings(game_id)

        for position, ranking in enumerate(rankings, start=1):
            ranking["RankID"] = position

        return success_response(
            {"Games": [game], "Rankings": rankings},
            "Ranking loaded successfully",
        )
    except Exception as e:
        print(f"{LOG_PREFIX} get_rankings: {e}")
        return error_response("internal_error", "Failed to get rankings", 500)
