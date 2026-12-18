from database import db
from sqlalchemy import select
from models.forum_model import Forum, ForumPost


def get_forums(limit: int, cursor: int | None = None) -> list[Forum]:
    # newest first; the cursor is the last forum_id already seen
    query = select(Forum).order_by(Forum.forum_id.desc()).limit(limit)
    if cursor:
        query = query.where(Forum.forum_id < cursor)
    return db.session.execute(query).scalars().all()


def get_posts(forum_id: int, limit: int, cursor: int | None = None) -> list[ForumPost]:
    # oldest first, so a thread reads top to bottom
    query = select(ForumPost).where(ForumPost.forum_id == forum_id)
    if cursor:
        query = query.where(ForumPost.post_id > cursor)
    query = query.order_by(ForumPost.post_id).limit(limit)
    return db.session.execute(query).scalars().all()


def get_forum(forum_id: int) -> Forum | None:
    return db.session.get(Forum, forum_id)


def get_post(post_id: int) -> ForumPost | None:
    return db.session.get(ForumPost, post_id)


def save(item):
    db.session.add(item)
    db.session.commit()
    db.session.refresh(item)
    return item


def delete(item) -> None:
    db.session.delete(item)
    db.session.commit()
