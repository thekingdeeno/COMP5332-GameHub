from database import db
from sqlalchemy import text


def get_game(game_id):
    query = text("""
        SELECT game_id, title, genre, platform
        FROM game
        WHERE game_id = :game_id
    """)

    game = db.session.execute(query, {"game_id": game_id}).mappings().first()

    return dict(game) if game else None


def get_rankings(game_id):
    query = text("""
        SELECT ranking.ranking_id, ranking.user_id, user.username,
               ranking.score, ranking.verification_status
        FROM ranking
        JOIN user ON ranking.user_id = user.user_id
        WHERE ranking.game_id = :game_id
          AND ranking.score IS NOT NULL
        ORDER BY ranking.score DESC, ranking.ranking_id ASC
    """)

    rankings = db.session.execute(query, {"game_id": game_id}).mappings().all()

    return [dict(ranking) for ranking in rankings]