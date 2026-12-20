from flask import Blueprint, request, g 
from helpers.utils import api_response, error_response
from modules.review import review_controller
from middlewares import auth_middleware

review_routes = Blueprint("review", __name__, url_prefix="/review")


@review_routes.get("/game/<int:game_id>")
def get_reviews_by_game(game_id: int):
    return review_controller.get_by_game_id(game_id)


@review_routes.get("/<int:review_id>")
def get_review_by_id(review_id: int):
    return review_controller.get_by_review_id(review_id)


@review_routes.post("/")
@auth_middleware.auth
@auth_middleware.active_user_required
def create_review():
    data = request.get_json(silent=True) or {}
    game_id = data.get("game_id")
    rating = data.get("rating")
    review_text = data.get("review_text")

    if None in (game_id, rating, review_text):
        return api_response(
            error_response(
                "missing_fields",
                "Missing required fields: game_id, rating, review_text",
                400,
            )
        )

    return review_controller.post_review(
        int(g.user_id),
        int(game_id),
        int(rating),
        str(review_text),
    )


@review_routes.put("/<int:review_id>")
@review_routes.patch("/<int:review_id>")
@auth_middleware.auth
@auth_middleware.active_user_required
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
        g.user_id,
        review_id,
        int(rating),
        str(review_text),
    )


@review_routes.delete("/<int:review_id>")
@auth_middleware.auth
@auth_middleware.active_user_required
def remove_review(review_id: int):
    return review_controller.delete_review(
        g.user_id,
        review_id
        )
