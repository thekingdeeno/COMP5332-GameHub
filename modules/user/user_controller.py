from modules.user import user_service

def get_users():
    data = user_service.get_users()
    return data, 200