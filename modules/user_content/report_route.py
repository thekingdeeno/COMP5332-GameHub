from flask import Blueprint
from modules.user_content import report_controller
from middlewares import auth_middleware

report_routes = Blueprint(
    "report",
    __name__,
    url_prefix="/reports"
)


@report_routes.post("")
@auth_middleware.auth
@auth_middleware.active_user_required
def create_report():
    return report_controller.create_report()