from flask import Blueprint, request
from helpers.utils import api_response, error_response
from modules.review import review_controller

review_routes = Blueprint("review", __name__, url_prefix="/review")


@review_routes.get("/game/<int:game_id>")
def get_reviews_by_game(game_id: int):
    return review_controller.get_by_game_id(game_id)


@review_routes.get("/<int:review_id>")
def get_review_by_id(review_id: int):
    return review_controller.get_by_review_id(review_id)


@review_routes.post("/")
def create_review():
    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id")
    game_id = data.get("game_id")
    rating = data.get("rating")
    review_text = data.get("review_text")

    if None in (user_id, game_id, rating, review_text):
        return api_response(
            error_response(
                "missing_fields",
                "Missing required fields: user_id, game_id, rating, review_text",
                400,
            )
        )

    return review_controller.post_review(
        int(user_id),
        int(game_id),
        int(rating),
        str(review_text),
    )


@review_routes.put("/<int:review_id>")
@review_routes.patch("/<int:review_id>")
def update_review(review_id: int):
    data = request.get_json(silent=True) or {}
    rating = data.get("rating")
    review_text = data.get("review_text")

    if rating is None or review_text is None:
        return api_response(
            error_response(
                "missing_fields",
                "Missing required fields: rating, review_text",
                400,
            )
        )

    return review_controller.edit_review(
        review_id,
        int(rating),
        str(review_text),
    )


@review_routes.delete("/<int:review_id>")
def remove_review(review_id: int):
    return review_controller.delete_review(review_id)
