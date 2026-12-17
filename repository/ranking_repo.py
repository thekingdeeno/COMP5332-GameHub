from database import db
from sqlalchemy import text


def get_game(game_id):
    query = text("""
        SELECT GameID, Title, Genre, Platform
        FROM Game
        WHERE GameID = :game_id
    """)

    game = db.session.execute(query, {"game_id": game_id}).mappings().first()

    return dict(game) if game else None


def get_rankings(game_id):
    query = text("""
        SELECT Ranking.RankingID, Ranking.UserID, User.Username,
               Ranking.Score, Ranking.VerificationStatus
        FROM Ranking
        JOIN User ON Ranking.UserID = User.UserID
        WHERE Ranking.GameID = :game_id
          AND Ranking.Score IS NOT NULL
        ORDER BY Ranking.Score DESC, Ranking.RankingID ASC
    """)

    rankings = db.session.execute(query, {"game_id": game_id}).mappings().all()

    return [dict(ranking) for ranking in rankings]