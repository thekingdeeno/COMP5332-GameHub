from repository import user_repo, friendship_repo, message_repo


# gets friendlist from a user
def get_friends(user_id: int):
    user = user_repo.get_user_by_id(user_id)
    if user is None:
        return {
            "error": "invalid_userid",
            "status": 404,
            "message": "invalid UserID",
            "field": "UserID",
            "statusCode": 404,
        }
    # shpows accepted users
    rows = friendship_repo.get_friendships_by_status(user_id, "accepted")
    # makes an empty list, gonna add to it
    friends = []
    for row in rows:
        # when getting accepted users, if the requester is the same as the main user
        if row.user_id == user_id:
            # asssign to the list the reciepient as the other user
            other_id = row.friend_user_id

        else:
            # if the lists reciepient is the main user (requester) in the list
            other_id = row.user_id
            # assign the reciepient as the requester

        other = user_repo.get_user_by_id(other_id)
        if other is None:
            continue
        # adds to the empty list by the get user by id func
        friends.append(
            {
                "friendship_id": row.friendship_id,
                "user_id": other.user_id,
                "username": other.username,
            }
        )
    return {"status": True, "data": friends, "statusCode": 200}


def send_request(user_id: int, other_userid: int):
    # cant send friend req to thesmelves
    if user_id == other_userid:
        return {
            "error": "self_request",
            "status": 400,
            "message": "You cannot send a friend request to yourself",
            "field": "FriendUserID",
            "statusCode": 400,
        }
    # cant find the user
    friend = user_repo.get_user_by_id(other_userid)
    if friend is None:
        return {
            "error": "invalid_userid",
            "status": 404,
            "message": "No user exists with that ID",
            "field": "UserID",
            "statusCode": 404,
        }
    # if a row exists bvetween the 2 users, considering both directions
    existing = friendship_repo.get_friendship_between(user_id, other_userid)

    if existing is not None:
        return {
            "error": "duplicate_request",
            "status": 409,
            "message": "A friend request or friendship already exists between these users",
            "field": "FriendUserID",
            "statusCode": 409,
        }

    friendship = friendship_repo.create_friendship(user_id, other_userid)
    return {"status": True, "data": friendship.get_data(), "statusCode": 201}


def accept_request(user_id: int, other_userid: int):
    row = friendship_repo.get_friendship_between(user_id, other_userid)
    # friend req not found
    if row is None:
        return {
            "error": "request_not_found",
            "status": 404,
            "message": "Friend request not found",
            "field": "UserID",
            "statusCode": 404,
        }
    # just incase friend request is being accepted by requester? even tho they sent it lol
    if row.friend_user_id != user_id:
        return {
            "error": "not_recipient",
            "status": 403,
            "message": "Only the recipient can accept the friend request.",
            "field": "UserID",
            "statusCode": 403,
        }
    if row.status == "accepted":
        return {
            "error": "already_friends",
            "status": 409,
            "message": "You are already friends with this user",
            "field": "UserID",
            "statusCode": 409,
        }

    updated = friendship_repo.update_status(row, "accepted")
    return {"status": True, "data": updated.get_data(), "statusCode": 200}


def get_messages(user_id: int, other_userid: int):
    # the other user must exist, otherwise 404 invalid_userid
    if user_repo.get_user_by_id(other_userid) is None:
        return {
            "error": "invalid_userid",
            "status": 404,
            "message": "No user exists with that ID",
            "field": "UserID",
            "statusCode": 404,
        }

    # only accepted friends can read a conversation, otherwise 403 not_friends
    row = friendship_repo.get_friendship_between(user_id, other_userid)
    if row is None or row.status != "accepted":
        return {
            "error": "not_friends",
            "status": 403,
            "message": "You can only view messages with users who are your friends",
            "field": "UserID",
            "statusCode": 403,
        }

    # both directions, oldest first (the repo orders by message_id)
    messages = message_repo.get_messages_between(user_id, other_userid)
    return {
        "status": True,
        "data": [m.get_data() for m in messages],
        "statusCode": 200,
    }


def send_message(user_id: int, other_userid: int, content: str):
    # no empty message
    if not content or not content.strip():
        return {
            "error": "empty_message",
            "status": 400,
            "message": "A message cannot be empty",
            "field": "Content",
            "statusCode": 400,
        }

    # sender must exist and be active
    sender = user_repo.get_user_by_id(user_id)
    if sender is None or sender.account_status != "active":
        return {
            "error": "account_restricted",
            "status": 403,
            "message": "Your account is not allowed to send messages",
            "field": "AccountStatus",
            "statusCode": 403,
        }

    #  receiver must exist
    receiver = user_repo.get_user_by_id(other_userid)
    if receiver is None:
        return {
            "error": "invalid_userid",
            "status": 404,
            "message": "No user exists with that ID",
            "field": "UserID",
            "statusCode": 404,
        }

    # messages are only allowed between accepted friends
    row = friendship_repo.get_friendship_between(user_id, other_userid)
    if row is None or row.status != "accepted":
        return {
            "error": "not_friends",
            "status": 403,
            "message": "You can only message users who are your friends",
            "field": "UserID",
            "statusCode": 403,
        }

    # after all of that, then u may send the msg
    message = message_repo.create_message(user_id, other_userid, content)
    return {"status": True, "data": message.get_data(), "statusCode": 201}
