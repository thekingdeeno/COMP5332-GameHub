from helpers import utils, jwt
from repository import user_repo

def list_games():
    try:
        games = user_repo.list_games()
        return {
            "status": True,
            "data": games,
            "message": "Games retrieved successfully"
        }
    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": str(e)
        }

def get_game(game_id):
    try:
        game = user_repo.get_game_by_id(game_id)
        if not game:
            return {
                "status": False,
                "message": "Game not found"
            }
        return {
            "status": True,
            "data": game,
            "message": "Game retrieved successfully"
        }
    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": str(e)
        }

def add_release(game_data):
    try:
        game = user_repo.add_game(
            title=game_data["title"],
            description=game_data.get("description", ""),
            release_date=game_data.get("release_date"),
            developer=game_data.get("developer", ""),
            publisher=game_data.get("publisher", ""),
            genre=game_data.get("genre", ""),
            platform=game_data.get("platform", "")
        )
        return {
            "status": True,
            "data": game,
            "message": "Game added successfully"
        }
    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": str(e)
        }