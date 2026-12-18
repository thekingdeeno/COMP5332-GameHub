from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias


class FriendshipStatus(db.Model):
    __tablename__ = "friendship_statuses"

    name: Mapped[str] = mapped_column(String, primary_key=True)
