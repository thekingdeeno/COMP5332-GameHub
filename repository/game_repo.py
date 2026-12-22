from database import db
from sqlalchemy import select
from models.game_model import Game

def create_game(
    title: str,
    description: str,
    release_date: str,
    developer: str,
    publisher: str,
    genre: str,
    platform: str | None = None,
    storefront_url: str | None = None,
) -> Game:
    game = Game(
        title=title,
        description=description,
        release_date=release_date,
        developer=developer,
        publisher=publisher,
        genre=genre,
        platform=platform,
        storefront_url=storefront_url,
    )
    db.session.add(game)
    db.session.commit()
    db.session.refresh(game)
    return game

def get_games() -> list[Game]:
    return db.session.scalars(select(Game)).all()

def get_game_by_id(game_id: int) -> Game | None:
    return db.session.get(Game, game_id)


def get_title(game_id: int) -> str | None:
    return db.session.scalar(select(Game.title).where(Game.game_id == game_id))

def get_genres() -> list[str]:
    return db.session.scalars(select(Game.genre).distinct()).all()

def get_game_by_producer(producer: str) -> list[Game]:
    return db.session.scalars(
        select(Game).where(Game.developer == producer)
    ).all()

def get_game_by_publisher(publisher: str) -> list[Game]:
    return db.session.scalars(
        select(Game).where(Game.publisher == publisher)
    ).all()

def get_game_platforms(game_id: int) -> list[str]:
    return db.session.scalars(
        select(Game.platform).where(Game.game_id == game_id)
    ).all()

def get_storefront_url(game_id: int) -> str | None:
    return db.session.scalar(
        select(Game.storefront_url).where(Game.game_id == game_id)
    )
