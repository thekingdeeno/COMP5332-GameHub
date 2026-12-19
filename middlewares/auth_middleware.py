from functools import wraps
from flask import request, g
from helpers import jwt
from helpers.utils import api_response, error_response

def auth(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        token = auth.removeprefix("Bearer ").strip()
        if not token:
            return api_response(error_response("missing_token", "Missing token", 401))
        try:
            payload = jwt.decode_access_token(token)
        except Exception:
            return api_response(error_response("invalid_token", "Invalid or expired token", 401))
        g.user_id = int(payload["user_id"])
        g.jwt_payload = payload
        return view(*args, **kwargs)
    return wrapper