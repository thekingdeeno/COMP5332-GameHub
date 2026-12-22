from functools import wraps
from flask import request, g
from helpers import jwt
from helpers.utils import api_response, error_response
from repository import user_repo

def auth(allow_suspended=False):
    def decorator(view): 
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

            account_status = (user.account_status or "").lower()

            if account_status == "banned":
                return api_response(
                    error_response(
                        "account_banned",
                        "Your account has been banned.",
                        403
                    )
                )

            if account_status == "suspended" and not allow_suspended:
                return api_response(
                    error_response(
                        "account_suspended",
                        "Your account is suspended. This action is not allowed.",
                        403
                    )
                )

            if user.role:
                g.role = user.role

            return view(*args, **kwargs)
            
        return wrapper
    
    return decorator