from sqlalchemy import select
from database import db
from models.review_model import Review

def get_by_game_id(game_id: int) -> list[Review]:
    statement = (
        select(Review)
        .where(Review.game_id == game_id)
    )
    return list(db.session.scalars(statement).all())

def get_by_review_id(review_id: int) -> Review | None:
    statement = (
        select(Review)
        .where(Review.review_id == review_id)
    )
    return db.session.scalar(statement)


def post_review(user_id: int, game_id: int, rating: int, review_text: str) -> Review:
    r = Review(
        user_id=user_id,
        game_id=game_id,
        rating=rating,
        text=review_text,
    )
    db.session.add(r)
    db.session.commit()
    return r


def edit_review(review_id: int, rating: int, review_text: str) -> Review | None:
    r = get_by_review_id(review_id)
    if r is None:
        return None

    r.rating = rating
    r.text = review_text

    db.session.commit()
    return r

def delete_review(review_id: int):
    r = get_by_review_id(review_id)
    if r is None:
        return False

    db.session.delete(r)
    db.session.commit()
    return True
