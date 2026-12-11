from database import db
from sqlalchemy import select
from models.user_model import User

def get_users():
    users: list[User]= db.session.execute(
        select(User)
    ).scalars().all()

    return users


def create_user(
    username: str,
    email: str,
    password_hash: str,
    role: str = "user",
    account_status: str = "active",
    reviewer_verified: int | None = None,
) -> User:
    user = User(
        username=username,
        email=email,
        password_hash=password_hash,
        role=role,
        account_status=account_status,
        reviewer_verified=reviewer_verified,
    )
    db.session.add(user)
    db.session.commit()
    db.session.refresh(user)
    return user
