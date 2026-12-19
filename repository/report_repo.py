from database import db
from modules.report_model import Report


def create_report(
    reporter_id: int,
    target_type: str,
    target_id: int,
    reason: str,
) -> Report:

    report = Report(
        reporter_id=reporter_id,
        target_type=target_type,
        target_id=target_id,
        reason=reason,
        status="Pending",
    )

    db.session.add(report)
    db.session.commit()
    db.session.refresh(report)

    return report
