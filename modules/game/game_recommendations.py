from flask import request, g
from game_service import game_service
from helpers.utils import api_response

def get_game_recommendations():
    """
    Get game recommendations for the authenticated user.
    """
    user_id = g.user_id  # Assuming user_id is set in the global context after authentication
    recommendations = game_service.get_game_recommendations(user_id)
    
    if recommendations:
        return api_response(success=True, data=recommendations)
    else:
        return api_response(success=False, message="No recommendations found."), 404

def get_game_recommendations_by_genre(genre_id):
    """
    Get game recommendations for the authenticated user based on a specific genre.
    """
    user_id = g.user_id  # Assuming user_id is set in the global context after authentication
    recommendations = game_service.get_game_recommendations_by_genre(user_id, genre_id)
    
    if recommendations:
        return api_response(success=True, data=recommendations)
    else:
        return api_response(success=False, message="No recommendations found for this genre."), 404