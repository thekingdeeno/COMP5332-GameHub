from utils import hash_password
from repository import user_repo

def get_users():
    users = user_repo.get_users()
    data = []
    for user in users:
        data.append(user.get_data())
    return {"status": "ok", "data": data}


def create_user(
    username: str,
    email: str,
    password: str,
    role: str = "user",
    account_status: str = "active",
    reviewer_verified: int | None = None,
):

    user = user_repo.create_user(
        username=username,
        email=email,
        password_hash=hash_password(password),
        role=role,
        account_status=account_status,
        reviewer_verified=reviewer_verified,
    )
    return {"status": "ok", "data": user.get_data()}