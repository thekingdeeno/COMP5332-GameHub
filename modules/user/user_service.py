from helpers import utils, jwt
from helpers.utils import success_response, error_response
from repository import user_repo, profile_repo

LOG_PREFIX = "[USER_SERVICE]"


def get_users():
    try:
        users = user_repo.get_users()
        data = []
        for user in users:
            data.append(user.get_data())
        return success_response(data, "Users loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_users: {e}")
        return error_response("internal_error", "Failed to get users", 500)


def create_user(user):
    try:
        if user_repo.get_user_by_username(user["username"]):
            return error_response(
                "username_taken", "Username is already taken", 409, "username"
            )
        if user_repo.get_user_by_email(user["email"]):
            return error_response(
                "email_taken", "Email is already taken", 409, "email"
            )
        res = user_repo.create_user(
            username=user["username"],
            email=user["email"],
            password_hash=utils.hash_password(user["password"]),
            # Public signup never chooses privileges: ignore any role,
            # account_status or reviewer_verified sent by the client
            role="user",
            account_status="active",
            reviewer_verified=None,
        )

        profile_repo.create_profile(res.user_id, bio="", avatar_url="")

        return success_response(res.get_data(), "User created", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} create_user: {e}")
        return error_response("internal_error", "Failed to create user", 500)



def get_user(user_id):
    try:
        user = user_repo.get_user_by_id(user_id)

        if not user:
            return error_response(
                "invalid_userid",
                "User not found",
                404,
                "user_id"
            )

        profile = profile_repo.get_profile_by_user_id(user_id)

        data = user.get_data()
        data["profile"] = profile.get_data() if profile else None

        return success_response(data, "Own profile loaded successfully")

    except Exception as e:
        print(f"{LOG_PREFIX} get_my_profile: {e}")
        return error_response(
            "internal_error",
            "Failed to get own profile",
            500
        )


def get_public_profile(user_id):
    """Return only the public information of another user's profile."""
    try:
        user = user_repo.get_user_by_id(user_id)

        if not user:
            return error_response(
                "invalid_userid",
                "User not found",
                404,
                "user_id"
            )

        profile = profile_repo.get_profile_by_user_id(user_id)

        if not profile:
            return error_response(
                "profile_not_found",
                "Profile not found",
                404,
                "user_id"
            )

        if profile.visibility.lower() != "public":
            return error_response(
                "private_profile",
                "This user's profile is private",
                403
            )

        data = {
            "UserID": user.user_id,
            "Username": user.username,
            "profile": profile.get_data()
        }

        return success_response(data, "Public profile loaded successfully")

    except Exception as e:
        print(f"{LOG_PREFIX} get_public_profile: {e}")
        return error_response(
            "internal_error",
            "Failed to get public profile",
            500
        )


def get_user_by_username(username):
    """Look a player up by exact username (used when searching for friends).

    Returns only the id and username. The profile (bio, avatar) is included
    when it is public, so a private user can still be found and befriended.
    """
    try:
        username = str(username or "").strip()
        user = user_repo.get_user_by_username(username) if username else None

        if not user:
            return error_response(
                "user_not_found",
                "No player found with that username",
                404,
                "username"
            )

        profile = profile_repo.get_profile_by_user_id(user.user_id)
        is_public = bool(profile and (profile.visibility or "").lower() == "public")

        data = {
            "UserID": user.user_id,
            "Username": user.username,
            "profile": profile.get_data() if is_public else None,
        }

        return success_response(data, "User found")

    except Exception as e:
        print(f"{LOG_PREFIX} get_user_by_username: {e}")
        return error_response(
            "internal_error",
            "Failed to look up user",
            500
        )
