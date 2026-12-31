from helpers.utils import success_response, error_response
from repository import user_repo, friendship_repo, message_repo

LOG_PREFIX = "[FRIENDSHIP_SERVICE]"


# gets friendlist from a user
def get_friends(user_id: int):
    try:
        user = user_repo.get_user_by_id(user_id)
        if user is None:
            return error_response("invalid_userid", "invalid UserID", 404, "UserID")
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
        return success_response(friends, "Friends loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_friends: {e}")
        return error_response("internal_error", "Failed to get friends", 500)


# pending friend requests sent to this user
def get_incoming_requests(user_id: int):
    try:
        requests = []
        for row in friendship_repo.get_incoming_requests(user_id):
            sender = user_repo.get_user_by_id(row.user_id)
            if sender is None:
                continue
            requests.append(
                {
                    "friendship_id": row.friendship_id,
                    "user_id": sender.user_id,
                    "username": sender.username,
                }
            )
        return success_response(requests, "Friend requests loaded")
    except Exception as e:
        print(f"{LOG_PREFIX} get_incoming_requests: {e}")
        return error_response("internal_error", "Failed to get friend requests", 500)


def send_request(user_id: int, other_userid: int):
    try:
        # cant send friend req to thesmelves
        if user_id == other_userid:
            return error_response(
                "self_request",
                "You cannot send a friend request to yourself",
                400,
                "FriendUserID",
            )
        # cant find the user
        friend = user_repo.get_user_by_id(other_userid)
        if friend is None:
            return error_response(
                "invalid_userid", "No user exists with that ID", 404, "UserID"
            )
        # if a row exists bvetween the 2 users, considering both directions
        existing = friendship_repo.get_friendship_between(user_id, other_userid)

        if existing is not None:
            return error_response(
                "duplicate_request",
                "A friend request or friendship already exists between these users",
                409,
                "FriendUserID",
            )

        friendship = friendship_repo.create_friendship(user_id, other_userid)
        return success_response(friendship.get_data(), "Friend request sent", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} send_request: {e}")
        return error_response("internal_error", "Failed to send friend request", 500)


def accept_request(user_id: int, other_userid: int):
    try:
        row = friendship_repo.get_friendship_between(user_id, other_userid)
        # friend req not found
        if row is None:
            return error_response(
                "request_not_found", "Friend request not found", 404, "UserID"
            )
        # just incase friend request is being accepted by requester? even tho they sent it lol
        if row.friend_user_id != user_id:
            return error_response(
                "not_recipient",
                "Only the recipient can accept the friend request.",
                403,
                "UserID",
            )
        if row.status == "accepted":
            return error_response(
                "already_friends",
                "You are already friends with this user",
                409,
                "UserID",
            )

        updated = friendship_repo.update_status(row, "accepted")
        return success_response(updated.get_data(), "Friend request accepted")
    except Exception as e:
        print(f"{LOG_PREFIX} accept_request: {e}")
        return error_response("internal_error", "Failed to accept friend request", 500)


# removes the relationship between two users: declines a request sent to you,
# cancels one you sent, or unfriends an accepted friend
def remove_friendship(user_id: int, other_userid: int):
    try:
        if user_id == other_userid:
            return error_response(
                "self_request", "You cannot remove yourself", 400, "UserID"
            )

        row = friendship_repo.get_friendship_between(user_id, other_userid)
        if row is None:
            return error_response(
                "friendship_not_found",
                "No friendship or friend request exists with this user",
                404,
                "UserID",
            )

        if row.status == "accepted":
            message = "Friend removed"
        elif row.friend_user_id == user_id:
            message = "Friend request declined"
        else:
            message = "Friend request cancelled"

        friendship_repo.delete_friendship(row)
        return success_response(None, message)
    except Exception as e:
        print(f"{LOG_PREFIX} remove_friendship: {e}")
        return error_response("internal_error", "Failed to remove friendship", 500)


def get_messages(user_id: int, other_userid: int):
    try:
        # user must exist, otherwise 404 invalid_userid
        if user_repo.get_user_by_id(other_userid) is None:
            return error_response(
                "invalid_userid", "No user exists with that ID", 404, "UserID"
            )

        # only accepted friends can converse, otherwise 403 not_friends
        row = friendship_repo.get_friendship_between(user_id, other_userid)
        if row is None or row.status != "accepted":
            return error_response(
                "not_friends",
                "You can only view messages with users who are your friends",
                403,
                "UserID",
            )

        # both directions, oldest first
        messages = message_repo.get_messages_between(user_id, other_userid)
        return success_response(
            [m.get_data() for m in messages], "Messages loaded", 200
        )
    except Exception as e:
        print(f"{LOG_PREFIX} get_messages: {e}")
        return error_response("internal_error", "Failed to get messages", 500)


def send_message(user_id: int, other_userid: int, content: str):
    try:
        # no empty message
        if not content or not content.strip():
            return error_response(
                "empty_message", "A message cannot be empty", 400, "Content"
            )

        # sender must exist and be active
        sender = user_repo.get_user_by_id(user_id)
        if sender is None or sender.account_status != "active":
            return error_response(
                "account_restricted",
                "Your account is not allowed to send messages",
                403,
                "AccountStatus",
            )

        #  receiver must exist
        receiver = user_repo.get_user_by_id(other_userid)

        if receiver is None:
            return error_response(
                "invalid_userid", "No user exists with that ID", 404, "UserID"
            )

        if receiver.account_status != "active":
            return error_response(
                "account_restricted",
                "You cannot send messages to this user.",
                403,
                "AccountStatus",
            )

        # messages are only allowed between accepted friends
        row = friendship_repo.get_friendship_between(user_id, other_userid)
        if row is None or row.status != "accepted":
            return error_response(
                "not_friends",
                "You can only message users who are your friends",
                403,
                "UserID",
            )

        # after all of that, then u may send the msg
        message = message_repo.create_message(user_id, other_userid, content)
        return success_response(message.get_data(), "Message sent", 201)
    except Exception as e:
        print(f"{LOG_PREFIX} send_message: {e}")
        return error_response("internal_error", "Failed to send message", 500)
