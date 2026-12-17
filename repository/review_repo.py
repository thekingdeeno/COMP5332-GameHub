from database import db
from sqlalchemy import select
from models.review_model import Review

def get_by_game_id(game_id: int) -> list[Review]:
    statement = (
        select(Review)
        .where(Review.game_id == game_id)
    )
    return list(db.session.scalars(statement).all())


