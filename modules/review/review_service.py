from helpers.utils import success_response, error_response
from repository import review_repo

LOG_PREFIX = "[REVIEW_SERVICE]"


def get_by_game_id(game_id: int):
    try:
        reviews = review_repo.get_by_game_id(game_id)
        names = review_repo.get_usernames([r.user_id for r in reviews])
        data = [{**r.get_data(), "Username": names.get(r.user_id)} for r in reviews]
        return success_response(data, "Reviews loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_by_game_id: {e}")
        return error_response("internal_error", "Failed to get reviews", 500)


def get_by_review_id(review_id: int):
    try:
        review = review_repo.get_by_review_id(review_id)
        if review is None:
            return error_response(
                "invalid_reviewid", "Review not found", 404, "review_id"
            )
        return success_response(review.get_data(), "Review loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_by_review_id: {e}")
        return error_response("internal_error", "Failed to get review", 500)


def post_review(user_id: int, game_id: int, rating: int, review_text: str):
    try:
        cleaned_text = review_text.strip()
        if not cleaned_text:
            return error_response(
                "invalid_review_text", "Review text cannot be empty", 400, "review_text"
            )
        if rating < 1 or rating > 5:
            return error_response(
                "invalid_rating", "Rating must be between 1 and 5", 400, "rating"
            )

        if review_repo.get_game(game_id) is None:
            return error_response("invalid_gameid", "Game not found", 404, "game_id")

        if review_repo.get_by_user_and_game(user_id, game_id) is not None:
            return error_response(
                "already_reviewed",
                "You have already reviewed this game. Edit your review instead.",
                409,
            )

        review = review_repo.post_review(
            user_id=user_id,
            game_id=game_id,
            rating=rating,
            review_text=cleaned_text,
        )
        return success_response(review.get_data(), "Review created", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} post_review: {e}")
        return error_response("internal_error", "Failed to create review", 500)


def edit_review(user_id: int, review_id: int, rating: int, review_text: str):
    try:
        review = review_repo.get_by_review_id(review_id)

        if review is None:
            return error_response(
                "invalid_reviewid", "Review not found", 404, "review_id"
            )

        if review.user_id != user_id:
            return error_response(
                "forbidden", "You can only edit your own reviews.", 403
            )

        cleaned_text = review_text.strip()

        if not cleaned_text:
            return error_response(
                "invalid_review_text", "Review text cannot be empty", 400, "review_text"
            )

        if rating < 1 or rating > 5:
            return error_response(
                "invalid_rating", "Rating must be between 1 and 5", 400, "rating"
            )

        updated_review = review_repo.edit_review(
            review_id, rating, cleaned_text
        )

        return success_response(updated_review.get_data(), "Review updated")

    except Exception as e:
        print(f"{LOG_PREFIX} edit_review: {e}")
        return error_response("internal_error", "Failed to update review", 500)


def delete_review(user_id: int, review_id: int):
    try:
        review = review_repo.get_by_review_id(review_id)

        if review is None:
            return error_response(
                "invalid_reviewid", "Review not found", 404, "review_id"
            )

        if review.user_id != user_id:
            return error_response(
                "forbidden", "You can only delete your own reviews.", 403
            )

        deleted = review_repo.delete_review(review_id)

        if not deleted:
            return error_response(
                "invalid_reviewid", "Review not found", 404, "review_id"
            )

        return success_response(None, "Review deleted")

    except Exception as e:
        print(f"{LOG_PREFIX} delete_review: {e}")
        return error_response("internal_error", "Failed to delete review", 500)
