from sqlalchemy import select
from database import db
from models.collection_model import Collection
from models.game_model import Game


def get_game(game_id: int) -> Game | None:
    return db.session.get(Game, game_id)


def get_entry(user_id: int, game_id: int) -> Collection | None:
    statement = select(Collection).where(
        Collection.user_id == user_id, Collection.game_id == game_id
    )
    return db.session.scalar(statement)


def get_user_collection(user_id: int) -> list[tuple[Collection, Game]]:
    statement = (
        select(Collection, Game)
        .join(Game, Game.game_id == Collection.game_id)
        .where(Collection.user_id == user_id)
        .order_by(Collection.collection_id.desc())
    )
    return [(entry, game) for entry, game in db.session.execute(statement).all()]


def add_entry(user_id: int, game_id: int, status: str) -> Collection:
    entry = Collection(user_id=user_id, game_id=game_id, collection_status=status)
    try:
        db.session.add(entry)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return entry


def update_entry(entry: Collection, status: str) -> Collection:
    try:
        entry.collection_status = status
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    return entry


def delete_entry(entry: Collection) -> None:
    try:
        db.session.delete(entry)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
