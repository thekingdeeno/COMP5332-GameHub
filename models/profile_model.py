from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]


class Profile(db.Model):
    __tablename__ = "profile"

    profile_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.user_id"), unique=True)
    bio: Mapped[str | None] = mapped_column(String)
    avatar_url: Mapped[str | None] = mapped_column(String)
    visibility: Mapped[str] = mapped_column(String(20), default="public")

    def get_data(self) -> JSONDict:
        return {
            "profile_id": self.profile_id,
            "user_id": self.user_id,
            "bio": self.bio,
            "avatar_url": self.avatar_url,
            "visibility": self.visibility,
        }
