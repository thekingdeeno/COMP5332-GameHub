from helpers.utils import success_response, error_response
from repository import collection_repo, profile_repo, user_repo

LOG_PREFIX = "[COLLECTION_SERVICE]"

STATUSES = ("owned", "playing", "completed", "wishlist")


def _clean_status(status):
    status = str(status or "owned").strip().lower()
    return status if status in STATUSES else None


def _invalid_status():
    return error_response(
        "invalid_status",
        f"Status must be one of: {', '.join(STATUSES)}",
        400,
        "status",
    )


def _collection_for(user_id: int):
    rows = collection_repo.get_user_collection(user_id)
    return [entry.get_data(game) for entry, game in rows]


def get_my_collection(user_id: int):
    try:
        return success_response(_collection_for(user_id), "Collection loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_my_collection: {e}")
        return error_response("internal_error", "Failed to get collection", 500)


def get_public_collection(user_id: int):
    try:
        if user_repo.get_user_by_id(user_id) is None:
            return error_response("user_not_found", "User not found", 404, "user_id")

        profile = profile_repo.get_profile_by_user_id(user_id)
        if profile is None or (profile.visibility or "").lower() != "public":
            return error_response(
                "private_profile", "This user's collection is private", 403
            )

        return success_response(_collection_for(user_id), "Collection loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_public_collection: {e}")
        return error_response("internal_error", "Failed to get collection", 500)


def add_to_collection(user_id: int, game_id, status):
    try:
        if not isinstance(game_id, int) or isinstance(game_id, bool):
            return error_response(
                "invalid_gameid", "game_id must be a number", 400, "game_id"
            )

        clean_status = _clean_status(status)
        if clean_status is None:
            return _invalid_status()

        game = collection_repo.get_game(game_id)
        if game is None:
            return error_response("invalid_gameid", "Game not found", 404, "game_id")

        if collection_repo.get_entry(user_id, game_id) is not None:
            return error_response(
                "already_in_collection",
                "This game is already in your collection",
                409,
                "game_id",
            )

        entry = collection_repo.add_entry(user_id, game_id, clean_status)
        return success_response(entry.get_data(game), "Added to collection", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} add_to_collection: {e}")
        return error_response("internal_error", "Failed to add to collection", 500)


def update_status(user_id: int, game_id: int, status):
    try:
        clean_status = _clean_status(status) if status else None
        if clean_status is None:
            return _invalid_status()

        entry = collection_repo.get_entry(user_id, game_id)
        if entry is None:
            return error_response(
                "not_in_collection", "Game is not in your collection", 404, "game_id"
            )

        entry = collection_repo.update_entry(entry, clean_status)
        game = collection_repo.get_game(game_id)
        return success_response(entry.get_data(game), "Collection updated")
    except Exception as e:
        print(f"{LOG_PREFIX} update_status: {e}")
        return error_response("internal_error", "Failed to update collection", 500)


def remove_from_collection(user_id: int, game_id: int):
    try:
        entry = collection_repo.get_entry(user_id, game_id)
        if entry is None:
            return error_response(
                "not_in_collection", "Game is not in your collection", 404, "game_id"
            )

        collection_repo.delete_entry(entry)
        return success_response(None, "Removed from collection")
    except Exception as e:
        print(f"{LOG_PREFIX} remove_from_collection: {e}")
        return error_response("internal_error", "Failed to remove from collection", 500)
