from sqlalchemy import ForeignKey, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column
from typing import TypeAlias
from database import db

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]


class Review(db.Model):
    __tablename__ = "Review"

    review_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.user_id"), nullable=False, index=True)
    game_id: Mapped[int] = mapped_column(Integer, ForeignKey("games.game_id"), nullable=False, index=True)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)

    def get_data(self) -> JSONDict:
        return {
            "ReviewID": self.review_id,
            "UserID": self.user_id,
            "GameID": self.game_id,
            "Rating": self.rating,
            "ReviewText": self.text,
        }