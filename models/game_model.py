from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db


class Game(db.Model):
    __tablename__ = "game"

    game_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str | None] = mapped_column(String)
    description: Mapped[str | None] = mapped_column(String)
    genre: Mapped[str | None] = mapped_column(String)
    platform: Mapped[str | None] = mapped_column(String)
    release_date: Mapped[str | None] = mapped_column(String)
    developer: Mapped[str | None] = mapped_column(String)
    publisher: Mapped[str | None] = mapped_column(String)
    storefront_url: Mapped[str | None] = mapped_column(String)

    def get_data(self) -> dict:
        return {
            "game_id": self.game_id,
            "title": self.title,
            "description": self.description,
            "genre": self.genre,
            "platform": self.platform,
            "release_date": self.release_date,
            "developer": self.developer,
            "publisher": self.publisher,
            "storefront_url": self.storefront_url,
        }
