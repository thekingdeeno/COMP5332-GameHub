from repository import ranking_repo


def get_rankings(game_id):
    game = ranking_repo.get_game(game_id) if game_id > 0 else None

    if game is None:
        return {
            "error": "invalid_gameid",
            "status": 404,
            "message": "game has not been found",
            "field": "GameID"
        }, 404

    rankings = ranking_repo.get_rankings(game_id)

    for position, ranking in enumerate(rankings, start=1):
        ranking["RankID"] = position

    return {
        "message": "Ranking loaded successfully",
        "Games": [game],
        "Rankings": rankings
    }, 200