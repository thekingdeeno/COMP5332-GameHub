from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]

class User(db.Model):
    __tablename__ = "users"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), default="user")
    account_status: Mapped[str] = mapped_column(String(20), default="active")
    reviewer_verified: Mapped[str | None] = mapped_column(String(20))

    def get_data(self) -> JSONDict:
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "account_status": self.account_status,
            "reviewer_verified": self.reviewer_verified,
        }
