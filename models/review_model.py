from sqlalchemy import ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from typing import TypeAlias
from database import db
from models.game_model import Game

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]


class Review(db.Model):
    __tablename__ = "review"

    review_id: Mapped[int] = mapped_column("review_id", Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(
        "user_id", Integer, ForeignKey("user.user_id"), nullable=False, index=True
    )
    game_id: Mapped[int] = mapped_column(
        "game_id", Integer, ForeignKey("game.game_id"), nullable=False, index=True
    )
    rating: Mapped[int] = mapped_column("rating", Integer, nullable=False)
    text: Mapped[str] = mapped_column("review_text", Text, nullable=False)

    def get_data(self) -> JSONDict:
        return {
            "ReviewID": self.review_id,
            "UserID": self.user_id,
            "GameID": self.game_id,
            "Rating": self.rating,
            "ReviewText": self.text,
        }