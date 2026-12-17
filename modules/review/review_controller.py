from modules.review import review_service


def get_by_game_id(game_id: int):
    reviews = review_service.get_by_game_id(game_id)
    payload = [r.get_data() for r in reviews]
    return {"reviews": payload}, 200


def get_by_review_id(review_id: int):
    review = review_service.get_by_review_id(review_id)
    if review is None:
        return {"error": "Review not found"}, 404
    return {"review": review.get_data()}, 200


def post_review(user_id: int, game_id: int, rating: int, review_text: str):
    try:
        review = review_service.post_review(user_id, game_id, rating, review_text)
    except ValueError as exc:
        return {"error": str(exc)}, 400
    return {"review": review.get_data()}, 201


def edit_review(review_id: int, rating: int, review_text: str):
    try:
        review = review_service.edit_review(review_id, rating, review_text)
    except ValueError as exc:
        return {"error": str(exc)}, 400
    if review is None:
        return {"error": "Review not found"}, 404
    return {"review": review.get_data()}, 200


def delete_review(review_id: int):
    status = review_service.delete_review(review_id)
    if not status:
        return {"error": "Review not found"}, 404
    return {"status": status}, 200