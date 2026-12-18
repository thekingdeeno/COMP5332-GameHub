from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db


def iso(timestamp: str) -> str:
    # SQLite stores "YYYY-MM-DD HH:MM:SS" in UTC; the contract wants ISO 8601
    return timestamp.replace(" ", "T") + "Z"


class Forum(db.Model):
    __tablename__ = "forums"

    forum_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    created_by: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(String)
    created_at: Mapped[str] = mapped_column(String, server_default=db.func.current_timestamp())

    def get_data(self) -> dict:
        return {
            "forum_id": self.forum_id,
            "created_by": self.created_by,
            "title": self.title,
            "description": self.description,
            "created_at": iso(self.created_at),
        }


class ForumPost(db.Model):
    __tablename__ = "forum_posts"

    post_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    forum_id: Mapped[int] = mapped_column(ForeignKey("forums.forum_id"))
    author_id: Mapped[int] = mapped_column(ForeignKey("users.user_id"))
    content: Mapped[str] = mapped_column(String)
    created_at: Mapped[str] = mapped_column(String, server_default=db.func.current_timestamp())

    def get_data(self) -> dict:
        return {
            "post_id": self.post_id,
            "forum_id": self.forum_id,
            "author_id": self.author_id,
            "content": self.content,
            "created_at": iso(self.created_at),
        }
