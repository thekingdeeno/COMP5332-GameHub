from database import db
from models.report_model import Report
from sqlalchemy import select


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

def get_pending_reports():
    reports = db.session.execute(
        select(Report).where(Report.status == "Pending")
    ).scalars().all()

    return reports

def get_report_by_id(report_id: int):
    return db.session.execute(
        select(Report).where(Report.report_id == report_id)
    ).scalar_one_or_none()


def update_report_status(report: Report, status: str):
    report.status = status
    return report