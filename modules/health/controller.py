from .service import get_health_status

def get_health():
    data = get_health_status()
    return data, 200