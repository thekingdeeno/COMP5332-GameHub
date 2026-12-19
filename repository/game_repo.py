from database import db
from sqlalchemy import text
from models.game_model import Game

def create_game(
    title: str,
    description: str,
    release_date: str,
    developer: str,
    publisher: str,
    genre: str,
) -> Game:
    game = Game(
        title=title,
        description=description,
        release_date=release_date,
        developer=developer,
        publisher=publisher,
        genre=genre,
    )
    db.session.add(game)
    db.session.commit()
    db.session.refresh(game)
    return game

def get_games() -> list[Game]:
    statement = text("SELECT * FROM games")
    return db.session.scalars(statement).all()

def get_game_by_id(game_id: int) -> Game | None:
    statement = (
        text("SELECT * FROM games WHERE game_id = :game_id")
        .bindparams(game_id=game_id)
    )
    return db.session.scalar(statement)


def get_title(game_id: int) -> str | None:
    statement = text("SELECT title FROM games WHERE game_id = :game_id").bindparams(game_id=game_id)
    result = db.session.execute(statement).scalar()
    return result

def get_genres() -> list[str]:
    statement = text("SELECT DISTINCT genre FROM games")
    return db.session.scalars(statement).all()

def get_game_by_producer(producer_id: int) -> list[Game]:
    statement = text("SELECT * FROM games WHERE producer_id = :producer_id").bindparams(producer_id=producer_id)
    return db.session.scalars(statement).all()

def get_game_by_publisher(publisher_id: int) -> list[Game]:
    statement = text("SELECT * FROM games WHERE publisher_id = :publisher_id").bindparams(publisher_id=publisher_id)
    return db.session.scalars(statement).all()

def get_game_price(game_id: int) -> float | None:
    statement = text("SELECT price FROM games WHERE game_id = :game_id").bindparams(game_id=game_id)
    result = db.session.execute(statement).scalar()
    return result

def get_game_platforms(game_id: int) -> list[str]:
    statement = text("SELECT platform FROM games WHERE game_id = :game_id").bindparams(game_id=game_id)
    result = db.session.execute(statement).scalars().all()
    return result

def get_storefront_url(game_id: int) -> str | None:
    statement = text("SELECT storefront_url FROM games WHERE game_id = :game_id").bindparams(game_id=game_id)
    result = db.session.execute(statement).scalar()
    return result
