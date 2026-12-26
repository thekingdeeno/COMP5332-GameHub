from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from database import db
from typing import TypeAlias

JSONScalar: TypeAlias = str | int | float | bool | None
JSONDict: TypeAlias = dict[str, JSONScalar]


class Upload(db.Model):
    __tablename__ = "uploads"

    upload_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    uploader_id: Mapped[int] = mapped_column(
        ForeignKey("user.user_id"), nullable=False, index=True
    )
    category: Mapped[str] = mapped_column(String(50), nullable=False)
    url: Mapped[str] = mapped_column(String, nullable=False)
    path: Mapped[str] = mapped_column(String, nullable=False)
    file_type: Mapped[str | None] = mapped_column(String(20))
    file_format: Mapped[str | None] = mapped_column(String(20))
    file_name: Mapped[str | None] = mapped_column(String)
    created_at: Mapped[str] = mapped_column(
        String, server_default=db.func.current_timestamp()
    )
    updated_at: Mapped[str] = mapped_column(
        String, server_default=db.func.current_timestamp()
    )

    def get_data(self) -> JSONDict:
        return {
            "upload_id": self.upload_id,
            "uploader_id": self.uploader_id,
            "category": self.category,
            "url": self.url,
            "path": self.path,
            "file_type": self.file_type,
            "file_format": self.file_format,
            "file_name": self.file_name,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
