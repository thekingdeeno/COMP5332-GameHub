from sqlalchemy import select, or_, and_
from database import db
from models.message_model import Message


def create_message(sender_id: int, receiver_id: int, content: str) -> Message:

    message = Message(
        sender_id=sender_id,
        receiver_id=receiver_id,
        content=content,
    )
    db.session.add(message)
    db.session.commit()
    db.session.refresh(message)
    return message


def get_messages_between(user_id: int, other_user_id: int) -> list[Message]:
    return list(
        db.session.execute(
            select(Message)
            .where(
                or_(
                    and_(
                        Message.sender_id == user_id,
                        Message.receiver_id == other_user_id,
                    ),
                    and_(
                        Message.sender_id == other_user_id,
                        Message.receiver_id == user_id,
                    ),
                )
            )
            .order_by(Message.message_id)
        )
        .scalars()
        .all()
    )
