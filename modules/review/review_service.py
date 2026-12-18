from repository import review_repo


def get_by_game_id(game_id: int):
    return review_repo.get_by_game_id(game_id)


def get_by_review_id(review_id: int):
    return review_repo.get_by_review_id(review_id)


def post_review(user_id: int, game_id: int, rating: int, review_text: str):
    cleaned_text = review_text.strip()
    if not cleaned_text:
        raise ValueError("Review text cannot be empty")
    if rating < 1 or rating > 5:
        raise ValueError("Rating must be between 1 and 5")

    return review_repo.post_review(
        user_id=user_id,
        game_id=game_id,
        rating=rating,
        review_text=cleaned_text,
    )


def edit_review(review_id: int, rating: int, review_text: str):
    cleaned_text = review_text.strip()
    if not cleaned_text:
        raise ValueError("Review text cannot be empty")
    if rating < 1 or rating > 5:
        raise ValueError("Rating must be between 1 and 5")

    return review_repo.edit_review(review_id, rating, cleaned_text)


def delete_review(review_id: int) -> bool:
    return review_repo.delete_review(review_id)