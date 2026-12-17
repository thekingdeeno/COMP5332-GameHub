from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]

class User(db.Model):
    __tablename__ = "User"

    user_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(20), default="user")
    account_status: Mapped[str] = mapped_column(String(20), default="active")
    reviewer_verified: Mapped[int | None] = mapped_column(Integer)

    def get_data(self) -> JSONDict:
        return {
            "UserID": self.user_id,
            "Username": self.username,
            "Email": self.email,
            "Role": self.role,
            "AccountStatus": self.account_status,
            "ReviewerVerified": self.reviewer_verified,
        }
