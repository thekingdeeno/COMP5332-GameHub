from enums import roles
from helpers.utils import success_response, error_response
from models.forum_model import Forum, ForumPost
from repository import forum_repo, user_repo

LOG_PREFIX = "[FORUM_SERVICE]"

FORUMS_PER_PAGE = 30
POSTS_PER_PAGE = 20
MAX_TITLE = 150
MAX_TEXT = 5000


def error(code, status, message, field=None):
    return error_response(code, message, status, field)


def success(data, message, status=200):
    return success_response(data, message, status)


def check_can_write(user_id):
    # read from the database so a ban or suspension applies to existing tokens
    user = user_repo.get_user_by_id(user_id)
    if not user:
        return error("unauthorised", 401, "Please log in again")
    if user.account_status != "active":
        return error("account_restricted", 403, "Your account cannot make changes", "account_status")
    return None


def check_text(body, field, limit):
    value = body.get(field)
    if not isinstance(value, str) or not value.strip():
        return error(f"invalid_{field}", 400, f"{field.title()} cannot be empty", field)
    if len(value.strip()) > limit:
        return error(f"invalid_{field}", 400, f"{field.title()} must be {limit} characters or fewer", field)
    return None


def page(items, limit, id_name):
    # one extra row was fetched to find out whether there is a next page
    shown = items[:limit]
    next_cursor = getattr(shown[-1], id_name) if len(items) > limit else None
    return [item.get_data() for item in shown], next_cursor


def get_forums(cursor):
    try:
        items = forum_repo.get_forums(FORUMS_PER_PAGE + 1, cursor)
        forums, next_cursor = page(items, FORUMS_PER_PAGE, "forum_id")
        return success({"forums": forums, "next_cursor": next_cursor}, "Forums loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_forums: {e}")
        return error_response("internal_error", "Failed to get forums", 500)


def get_forum(forum_id, cursor):
    try:
        forum = forum_repo.get_forum(forum_id)
        if not forum:
            return error("invalid_forumid", 404, "Forum not found", "forum_id")
        items = forum_repo.get_posts(forum_id, POSTS_PER_PAGE + 1, cursor)
        posts, next_cursor = page(items, POSTS_PER_PAGE, "post_id")
        data = forum.get_data() | {"posts": posts, "next_cursor": next_cursor}
        return success(data, "Forum loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_forum: {e}")
        return error_response("internal_error", "Failed to get forum", 500)


def create_forum(user_id, body):
    try:
        problem = (check_can_write(user_id)
                   or check_text(body, "title", MAX_TITLE)
                   or check_text(body, "description", MAX_TEXT))
        if problem:
            return problem
        forum = forum_repo.save(Forum(
            created_by=user_id,
            title=body["title"].strip(),
            description=body["description"].strip(),
        ))
        return success(forum.get_data(), "Forum created", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} create_forum: {e}")
        return error_response("internal_error", "Failed to create forum", 500)


def create_post(user_id, forum_id, body):
    try:
        problem = check_can_write(user_id)
        if problem:
            return problem
        if not forum_repo.get_forum(forum_id):
            return error("invalid_forumid", 404, "Forum not found", "forum_id")
        problem = check_text(body, "content", MAX_TEXT)
        if problem:
            return problem
        post = forum_repo.save(ForumPost(
            forum_id=forum_id, author_id=user_id, content=body["content"].strip()
        ))
        return success(post.get_data(), "Post created", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} create_post: {e}")
        return error_response("internal_error", "Failed to create post", 500)


def delete_post(user_id, post_id):
    try:
        problem = check_can_write(user_id)
        if problem:
            return problem
        post = forum_repo.get_post(post_id)
        if not post:
            return error("invalid_postid", 404, "Post not found", "post_id")
        user = user_repo.get_user_by_id(user_id)
        if post.author_id != user_id and user.role not in (roles.MODERATOR, roles.ADMIN):
            return error("forbidden", 403, "You cannot delete this post")
        forum_repo.delete(post)
        return success(None, "Post deleted")
    except Exception as e:
        print(f"{LOG_PREFIX} delete_post: {e}")
        return error_response("internal_error", "Failed to delete post", 500)
