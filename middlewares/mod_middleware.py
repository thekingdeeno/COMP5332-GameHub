from functools import wraps
from helpers.utils import api_response, error_response
from flask import g

def verify(view):
    @wraps(view)
    def wrapper(*args, **kwargs):

        role = (getattr(g, "role", "") or "").lower()
        if role not in ("moderator", "admin"):
            return api_response(
                error_response(
                    "forbidden",
                    "Moderator access required",
                    403
                )
            )

        return view(*args, **kwargs)

    return wrapper