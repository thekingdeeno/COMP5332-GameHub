from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias
from models.friendship_status_model import FriendshipStatus

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]


class Friendship(db.Model):
    __tablename__ = "friendships"

    friendship_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    friend_user_id: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    status: Mapped[str] = mapped_column(ForeignKey("friendship_statuses.name"))

    def get_data(self) -> JSONDict:
        return {
            "friendship_id": self.friendship_id,
            "user_id": self.user_id,
            "friend_user_id": self.friend_user_id,
            "status": self.status,
        }
