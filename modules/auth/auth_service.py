from helpers import utils, jwt
from helpers.utils import success_response, error_response
from repository import user_repo

LOG_PREFIX = "[AUTH_SERVICE]"


def login(payload):
    try:
        email = payload['email']
        password = payload['password']

        user = user_repo.get_user_by_email(email)
        if not user:
            return error_response(
                "invalid_credentials",
                "Could not find user with this email",
                401,
            )

        check = utils.verify_password(password, user.password_hash)

        if not check:
            return error_response("invalid_credentials", "Incorrect Password", 401)
        
        if (user.account_status or "").lower() == "banned":
            return error_response(
                "account_banned",
                "Your account has been banned.",
                403
        )

        jwtToken = jwt.create_access_token(user.user_id, user.username)

        data = user.get_data()
        data["jwtToken"] = jwtToken

        return success_response(data, "Login Successful")
    except Exception as e:
        print(f"{LOG_PREFIX} login: {e}")
        return error_response("internal_error", "Failed to login", 500)
