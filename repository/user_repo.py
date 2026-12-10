from database import db
from sqlalchemy import select
from models.user_model import User

def get_users():
    users: list[User]= db.session.execute(
        select(User)
    ).scalars().all()

    return users
