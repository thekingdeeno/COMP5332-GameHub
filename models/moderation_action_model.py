from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database import db


class ModerationAction(db.Model):
    __tablename__ = "moderation_action"

    action_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    moderator_id: Mapped[int | None] = mapped_column(
        ForeignKey("user.user_id")
    )
    report_id: Mapped[int | None] = mapped_column(
        ForeignKey("reports.report_id")
    )
    target_user_id: Mapped[int | None] = mapped_column(
        ForeignKey("user.user_id")
    )
    action_type: Mapped[str | None] = mapped_column(String)
    reason: Mapped[str | None] = mapped_column(String)
    action_at: Mapped[str | None] = mapped_column(String)

    def get_data(self):
        return {
            "action_id": self.action_id,
            "moderator_id": self.moderator_id,
            "report_id": self.report_id,
            "target_user_id": self.target_user_id,
            "action_type": self.action_type,
            "reason": self.reason,
            "action_at": self.action_at,
        }