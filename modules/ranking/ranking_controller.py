from flask import current_app
from sqlalchemy.exc import SQLAlchemyError
from modules.ranking import ranking_service


def get_rankings(game_id):
    try:
        return ranking_service.get_rankings(game_id)
    except SQLAlchemyError:
        current_app.logger.exception("Could not load rankings")

        return {
            "error": "database_error",
            "status": 500,
            "message": "Could not load rankings"
        }, 500