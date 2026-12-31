from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db


class Collection(db.Model):
    __tablename__ = "collection"

    collection_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("user.user_id"), nullable=False, index=True
    )
    game_id: Mapped[int] = mapped_column(
        ForeignKey("game.game_id"), nullable=False, index=True
    )
    collection_status: Mapped[str | None] = mapped_column(String)

    def get_data(self, game=None) -> dict:
        data = {
            "collection_id": self.collection_id,
            "user_id": self.user_id,
            "game_id": self.game_id,
            "status": self.collection_status,
        }
        if game is not None:
            data["game"] = game.get_data()
        return data
