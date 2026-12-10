from repository import user_repo

def get_users():
    users = user_repo.get_users()
    data = []
    for user in users:
        data.append(user.get_data())
    return {"status": "ok", "data": data}

