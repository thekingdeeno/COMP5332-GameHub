from functools import wraps
from flask import request, g
from helpers import jwt
from helpers.utils import api_response, error_response
from repository import user_repo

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

        user = user_repo.get_user_by_id(g.user_id)

        if not user:
            return api_response(
                error_response("user_not_found", "User not found", 404)
            )

        if user.account_status.lower() == "banned":
            return api_response(
                error_response(
                    "account_banned",
                    "Your account has been banned.",
                    403
                )
            )

        return view(*args, **kwargs)
         
    return wrapper

def moderator_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        user = user_repo.get_user_by_id(g.user_id)

        if not user:
            return api_response(
                error_response("user_not_found", "User not found", 404)
            )

        if user.role.lower() not in ("moderator", "admin"):
            return api_response(
                error_response(
                    "forbidden",
                    "Moderator access required",
                    403
                )
            )

        return view(*args, **kwargs)

    return wrapper

def active_user_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        user = user_repo.get_user_by_id(g.user_id)

        if not user:
            return api_response(
                error_response("user_not_found", "User not found", 404)
            )

        if user.account_status.lower() == "suspended":
            return api_response(
                error_response(
                    "account_suspended",
                    "Your account is suspended. This action is not allowed.",
                    403
                )
            )

        return view(*args, **kwargs)

    return wrapper