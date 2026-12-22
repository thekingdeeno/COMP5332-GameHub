from repository import report_repo, user_repo


def create_report(reporter_id, target_type, target_id, reason):
    try:
        # Check required fields
        if not target_type or not target_id or not reason:
            return {
                "status": False,
                "message": "Target type, target ID and reason are required."
            }

        # Validate target ID
        try:
            target_id = int(target_id)
        except (TypeError, ValueError):
            return {
                "status": False,
                "message": "Target ID must be a valid number."
            }

        if target_id <= 0:
            return {
                "status": False,
                "message": "Target ID must be greater than zero."
            }

        # Validate target type
        target_type = target_type.strip().lower()

        if target_type not in ("users", "games"):
            return {
                "status": False,
                "message": "Target type must be Users or Games."
            }

        reason = reason.strip()

        if not reason:
            return {
                "status": False,
                "message": "Report reason cannot be empty."
            }

        # Check reported user exists and is not a moderator
        if target_type == "users":
            target_user = user_repo.get_user_by_id(target_id)

            if not target_user:
                return {
                    "status": False,
                    "message": "Reported user was not found.",
                    "statusCode": 404
                }

            if (target_user.role or "").lower() == "moderator":
                return {
                    "status": False,
                    "message": "You cannot report a moderator."
                }

        # Save report
        report = report_repo.create_report(
            reporter_id=reporter_id,
            target_type=target_type.title(),
            target_id=target_id,
            reason=reason
        )

        return {
            "status": True,
            "message": "Report submitted successfully.",
            "data": report.get_data(),
            "statusCode": 201
        }

    except Exception as e:
        print(e)
        return {
            "status": False,
            "message": "Unable to submit report."
        }
