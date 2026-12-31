from database import db
from sqlalchemy import and_, or_, select
from models.friendship_model import Friendship


def create_friendship(
    user_id: int,
    friend_user_id: int,
    status: str = "pending",
) -> Friendship:

    friendship = Friendship(
        user_id=user_id,
        friend_user_id=friend_user_id,
        status=status,
    )
    # stages the row in the
    db.session.add(friendship)
    # commits the transaction (saves changes)
    db.session.commit()
    # refreshes
    db.session.refresh(friendship)
    return friendship


#
# defines 2 people getting compared, puts it into friendship if it finds a row
# , or none if it doesnt
def get_friendship_between(user_id: int, other_user_id: int) -> Friendship | None:
    return (
        # sends query to sqlite
        db.session.execute(
            # get rows from friendship  table where  these conditions match
            select(Friendship).where(
                # or means one of the 2 conditions
                or_(
                    # and means 2 both conditions
                    and_(
                        Friendship.user_id == user_id,
                        Friendship.friend_user_id == other_user_id,
                    ),
                    and_(
                        Friendship.user_id == other_user_id,
                        Friendship.friend_user_id == user_id,
                    ),
                )
            )
        )
        # takes first matching row or none if nothing matched
        .scalars().first()
    )


# gets both accepted and pending users
def get_friendships_by_status(user_id: int, status: str) -> list[Friendship]:
    return list(
        db.session.execute(
            select(Friendship).where(
                and_(
                    Friendship.status == status,
                    or_(
                        Friendship.user_id == user_id,
                        Friendship.friend_user_id == user_id,
                    ),
                )
            )
        )
        .scalars()
        .all()
    )


# pending requests that other users have sent to this user
def get_incoming_requests(user_id: int) -> list[Friendship]:
    return list(
        db.session.execute(
            select(Friendship)
            .where(
                and_(
                    Friendship.friend_user_id == user_id,
                    Friendship.status == "pending",
                )
            )
            .order_by(Friendship.friendship_id.desc())
        )
        .scalars()
        .all()
    )


def update_status(friendship: Friendship, new_status: str) -> Friendship:
    friendship.status = new_status
    # sends update to db
    db.session.commit()
    # reloads saved row
    db.session.refresh(friendship)
    return friendship


def delete_friendship(friendship: Friendship) -> None:
    try:
        db.session.delete(friendship)
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
