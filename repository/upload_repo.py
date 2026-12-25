from sqlalchemy import delete, update
from database import db
from models.upload_model import Upload

LOG_PREFIX = "[UPLOAD_REPO]"


def record_upload(payload: dict) -> Upload:
    try:
        upload = Upload(**payload)
        db.session.add(upload)
        db.session.commit()
        db.session.refresh(upload)
        return upload
    except Exception as e:
        db.session.rollback()
        print(f"{LOG_PREFIX} record_upload: {e}")
        raise


def delete_upload_by_path(user_id: int, path: str) -> int:
    try:
        result = db.session.execute(
            delete(Upload).where(Upload.uploader_id == user_id, Upload.path == path)
        )
        db.session.commit()
        return result.rowcount
    except Exception as e:
        db.session.rollback()
        print(f"{LOG_PREFIX} delete_upload_by_path: {e}")
        raise


def update_upload(user_id: int, category: str, payload: dict) -> int:
    try:
        result = db.session.execute(
            update(Upload)
            .where(Upload.uploader_id == user_id, Upload.category == category)
            .values(**payload)
        )
        db.session.commit()
        return result.rowcount
    except Exception as e:
        db.session.rollback()
        print(f"{LOG_PREFIX} update_upload: {e}")
        raise
