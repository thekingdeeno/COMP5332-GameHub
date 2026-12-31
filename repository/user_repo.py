from database import db
from sqlalchemy import select
from models.user_model import User

def get_users():
    users: list[User]= db.session.execute(
        select(User)
    ).scalars().all()

    return users


def get_user_by_id(user_id: int) -> User | None:
    return db.session.execute(
        select(User).where(User.user_id == user_id)
    ).scalar_one_or_none()


def get_user_by_username(username: str) -> User | None:
    return db.session.execute(
        select(User).where(User.username == username)
    ).scalar_one_or_none()


def get_user_by_email(email: str) -> User | None:
    return db.session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()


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


def update_role(user: User, role: str):
    user.role = role
    return user


def update_account_status(user: User, status: str):
    user.account_status = status
    return user
