from flask import request, g
from modules.game import game_service
from helpers.utils import api_response

def get_game_state():
    """
    Get the current state of the game for the authenticated user.
    """
    user_id = g.user_id  # Assuming user_id is set in the global context after authentication
    game_state = game_service.get_game_state(user_id)
    
    if game_state:
        return api_response(success=True, data=game_state)
    else:
        return api_response(success=False, message="Game state not found."), 404