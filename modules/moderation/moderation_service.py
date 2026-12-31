from repository import report_repo, user_repo, moderation_repo
from database import db

def get_pending_reports():
    try:
        reports = report_repo.get_pending_reports()

        return {
            "status": True,
            "message": "Pending reports retrieved successfully.",
            "data": [report.get_data() for report in reports],
            "statusCode": 200
        }

    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": "Unable to retrieve pending reports.",
            "statusCode": 500
        }

def create_moderation_action(
    moderator_id,
    action_type,
    reason,
    report_id=None,
    target_user_id=None
):
    try:
        if not action_type or not reason:
            return {
                "status": False,
                "message": "Action type and reason are required."
            }

        action_type = action_type.strip().lower()
        reason = reason.strip()

        if action_type not in (
            "resolve_report",
            "dismiss_report",
            "suspend_user",
            "ban_user"
        ):
            return {
                "status": False,
                "message": "Invalid moderation action."
            }

        report = None
        user = None

        # Report moderation
        if action_type in ("resolve_report", "dismiss_report"):
            if not report_id:
                return {
                    "status": False,
                    "message": "Report ID is required."
                }

            try:
                report_id = int(report_id)
            except (TypeError, ValueError):
                return {
                    "status": False,
                    "message": "Invalid report ID."
                }

            report = report_repo.get_report_by_id(report_id)

            if not report:
                return {
                    "status": False,
                    "message": "Report not found.",
                    "statusCode": 404
                }

            if report.status != "Pending":
                return {
                    "status": False,
                    "message": "This report has already been reviewed."
                }

            new_status = (
                "Resolved"
                if action_type == "resolve_report"
                else "Dismissed"
            )

            report_repo.update_report_status(report, new_status)

            target_user_id = None

        # User moderation
        else:
            if not target_user_id:
                return {
                    "status": False,
                    "message": "Target user ID is required."
                }

            try:
                target_user_id = int(target_user_id)
            except (TypeError, ValueError):
                return {
                    "status": False,
                    "message": "Invalid target user ID."
                }

            user = user_repo.get_user_by_id(target_user_id)

            if not user:
                return {
                    "status": False,
                    "message": "Target user not found.",
                    "statusCode": 404
                }

            if (user.role or "").lower() == "moderator":
                return {
                    "status": False,
                    "message": "You cannot suspend or ban a moderator."
                }

            new_status = (
                "suspended"
                if action_type == "suspend_user"
                else "banned"
            )

            user_repo.update_account_status(user, new_status)

            report_id = None

        # Create the audit record in the same transaction
        action = moderation_repo.create_moderation_action(
            moderator_id=moderator_id,
            action_type=action_type,
            reason=reason,
            report_id=report_id,
            target_user_id=target_user_id
        )

        # One commit saves both changes together
        db.session.commit()

        return {
            "status": True,
            "message": "Moderation action completed successfully.",
            "data": action.get_data(),
            "statusCode": 201
        }

    except Exception as e:
        db.session.rollback()
        print(e)

        return {
            "status": False,
            "message": "Unable to complete moderation action.",
            "statusCode": 500
        }


# The only roles in the system. Everyone starts as "user"
ROLE_USER = "user"
ROLE_MODERATOR = "moderator"


def update_user_role(moderator_id, username, new_role, reason=None):
    try:
        username = str(username or "").strip()
        new_role = str(new_role or "").strip().lower()

        if not username:
            return {
                "status": False,
                "message": "Username is required.",
                "error": "missing_username",
                "field": "username",
                "statusCode": 400
            }

        if new_role not in (ROLE_USER, ROLE_MODERATOR):
            return {
                "status": False,
                "message": f"Role must be '{ROLE_USER}' or '{ROLE_MODERATOR}'.",
                "error": "invalid_role",
                "field": "role",
                "statusCode": 400
            }

        user = user_repo.get_user_by_username(username)

        if not user:
            return {
                "status": False,
                "message": "No player found with that username.",
                "error": "user_not_found",
                "field": "username",
                "statusCode": 404
            }

        if user.user_id == moderator_id:
            return {
                "status": False,
                "message": "You cannot change your own role.",
                "error": "self_role_change",
                "field": "username",
                "statusCode": 400
            }

        current_role = (user.role or ROLE_USER).lower()

        if current_role == new_role:
            return {
                "status": False,
                "message": f"{user.username} is already a {new_role}.",
                "error": "role_unchanged",
                "field": "username",
                "statusCode": 409
            }

        # A suspended or banned account should not be given moderator powers
        if new_role == ROLE_MODERATOR and (user.account_status or "").lower() != "active":
            return {
                "status": False,
                "message": "Only active accounts can be made moderators.",
                "error": "account_not_active",
                "field": "username",
                "statusCode": 403
            }

        user_repo.update_role(user, new_role)

        action = moderation_repo.create_moderation_action(
            moderator_id=moderator_id,
            action_type="promote_user" if new_role == ROLE_MODERATOR else "demote_user",
            reason=(reason or "").strip() or f"Role changed from {current_role} to {new_role}",
            target_user_id=user.user_id
        )

        db.session.commit()

        return {
            "status": True,
            "message": (
                f"{user.username} is now a moderator."
                if new_role == ROLE_MODERATOR
                else f"{user.username} is no longer a moderator."
            ),
            "data": {
                "user_id": user.user_id,
                "username": user.username,
                "role": new_role,
                "action": action.get_data()
            },
            "statusCode": 200
        }

    except Exception as e:
        db.session.rollback()
        print(e)

        return {
            "status": False,
            "message": "Unable to update the user's role.",
            "statusCode": 500
        }


def make_moderator(moderator_id, username, reason=None):
    return update_user_role(moderator_id, username, ROLE_MODERATOR, reason)


def remove_moderator(moderator_id, username, reason=None):
    return update_user_role(moderator_id, username, ROLE_USER, reason)

