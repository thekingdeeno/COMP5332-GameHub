from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]


class Message(db.Model):
    __tablename__ = "message"

    message_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    sender_id: Mapped[int] = mapped_column(ForeignKey("user.user_id"))
    receiver_id: Mapped[int] = mapped_column(ForeignKey("user.user_id"))
    content: Mapped[str] = mapped_column(String)

    def get_data(self) -> JSONDict:
        return {
            "message_id": self.message_id,
            "sender_id": self.sender_id,
            "receiver_id": self.receiver_id,
            "content": self.content,
        }
