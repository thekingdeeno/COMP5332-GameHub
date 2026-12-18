from flask import Blueprint
from . import controller

health_bp = Blueprint("health", __name__, url_prefix="/health")

@health_bp.get("")
def get_health():
    return controller.get_health()