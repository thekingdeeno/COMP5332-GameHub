from datetime import datetime
from database import db
from models.moderation_action_model import ModerationAction


def create_moderation_action(
    moderator_id: int,
    action_type: str,
    reason: str,
    report_id: int | None = None,
    target_user_id: int | None = None,
) -> ModerationAction:

    action = ModerationAction(
        moderator_id=moderator_id,
        report_id=report_id,
        target_user_id=target_user_id,
        action_type=action_type,
        reason=reason,
        action_at=datetime.now().isoformat(timespec="seconds"),
    )

    db.session.add(action)
    return action