from flask import Blueprint, request
from modules.auth import auth_controller

LOG_PREFIX = "[AUTH_ROUTE]"

auth_routes = Blueprint("auth", __name__, url_prefix="/auth")

@auth_routes.post("/login")
def login():
    body = request.get_json(silent=True) or {}
    print(f"{LOG_PREFIX} POST /auth/login email={body.get('email')!r} fields={sorted(body)}")

    result, status_code = auth_controller.login()

    print(f"{LOG_PREFIX} POST /auth/login -> {status_code} {result.get('error') or 'ok'}: {result.get('message')}")
    return result, status_code
