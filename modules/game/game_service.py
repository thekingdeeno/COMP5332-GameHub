from helpers.utils import success_response, error_response
from repository import game_repo

LOG_PREFIX = "[GAME_SERVICE]"


def list_games():
    return get_games()


def get_game(game_id):
    return get_game_by_id(game_id)


def add_release(game_data):
    try:
        title = game_data.get("title")
        if not title or not str(title).strip():
            return error_response("invalid_title", "Title is required", 400, "title")

        game = game_repo.create_game(
            title=str(title).strip(),
            description=game_data.get("description", ""),
            release_date=game_data.get("release_date"),
            developer=game_data.get("developer", ""),
            publisher=game_data.get("publisher", ""),
            genre=game_data.get("genre", ""),
            platform=game_data.get("platform"),
            storefront_url=game_data.get("storefront_url"),
        )
        return success_response(game.get_data(), "Game added successfully", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} add_release: {e}")
        return error_response("internal_error", "Failed to add game", 500)


def get_games():
    try:
        games = game_repo.get_games()
        return success_response([game.get_data() for game in games], "Games retrieved successfully")
    except Exception as e:
        print(f"{LOG_PREFIX} get_games: {e}")
        return error_response("internal_error", "Failed to get games", 500)


def get_genres():
    try:
        genres = game_repo.get_genres()
        return success_response(genres, "Genres retrieved successfully")
    except Exception as e:
        print(f"{LOG_PREFIX} get_genres: {e}")
        return error_response("internal_error", "Failed to get genres", 500)


def get_game_by_producer(producer):
    try:
        games = game_repo.get_game_by_producer(producer)
        return success_response(
            [game.get_data() for game in games], "Games retrieved successfully"
        )
    except Exception as e:
        print(f"{LOG_PREFIX} get_game_by_producer: {e}")
        return error_response("internal_error", "Failed to get games by producer", 500)


def get_game_by_publisher(publisher):
    try:
        games = game_repo.get_game_by_publisher(publisher)
        return success_response(
            [game.get_data() for game in games], "Games retrieved successfully"
        )
    except Exception as e:
        print(f"{LOG_PREFIX} get_game_by_publisher: {e}")
        return error_response("internal_error", "Failed to get games by publisher", 500)


def get_game_by_id(game_id):
    try:
        game = game_repo.get_game_by_id(game_id)
        if game is None:
            return error_response("invalid_gameid", "Game not found.", 404, "game_id")
        return success_response(game.get_data(), "Game retrieved successfully")
    except Exception as e:
        print(f"{LOG_PREFIX} get_game_by_id: {e}")
        return error_response("internal_error", "Failed to get game", 500)


def get_game_recommendations(user_id):
    try:
        games = game_repo.get_games()
        recommendations = [game.get_data() for game in games]
        if not recommendations:
            return error_response("no_recommendations", "No recommendations found.", 404)
        return success_response(recommendations, "Recommendations retrieved successfully")
    except Exception as e:
        print(f"{LOG_PREFIX} get_game_recommendations: {e}")
        return error_response("internal_error", "Failed to get game recommendations", 500)


def get_game_recommendations_by_genre(user_id, genre_id):
    try:
        target_genre = str(genre_id).strip().lower()
        games = game_repo.get_games()
        recommendations = [
            game.get_data()
            for game in games
            if (game.genre or "").lower() == target_genre
        ]
        if not recommendations:
            return error_response(
                "no_recommendations",
                "No recommendations found for this genre.",
                404,
            )
        return success_response(recommendations, "Recommendations retrieved successfully")
    except Exception as e:
        print(f"{LOG_PREFIX} get_game_recommendations_by_genre: {e}")
        return error_response("internal_error", "Failed to get game recommendations", 500)
