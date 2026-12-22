from helpers.utils import api_response
from modules.review import review_service


def get_by_game_id(game_id: int):
    return api_response(review_service.get_by_game_id(game_id))


def get_by_review_id(review_id: int):
    return api_response(review_service.get_by_review_id(review_id))


def post_review(user_id: int, game_id: int, rating: int, review_text: str):
    return api_response(
        review_service.post_review(user_id, game_id, rating, review_text)
    )


def edit_review(user_id: int, review_id: int, rating: int, review_text: str):
    return api_response(
        review_service.edit_review(user_id, review_id, rating, review_text)
    )


def delete_review(user_id: int, review_id: int):
    return api_response(
        review_service.delete_review(user_id, review_id)
    )
