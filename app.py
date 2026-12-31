from flask import Flask
from flask_cors import CORS
from pathlib import Path
from database import db
from helpers.utils import api_response, success_response

from modules.user.user_route import user_routes
from modules.auth.auth_route import auth_routes
from modules.user_content.report_route import report_routes
from modules.forum.forum_route import forum_routes
from modules.friendship.friendship_route import friendship_routes
from modules.ranking.ranking_route import ranking_routes
from modules.review.review_route import review_routes
from modules.game.game_route import game_routes
from modules.moderation.moderation_route import moderation_routes
from modules.upload.upload_route import upload_routes
from modules.collection.collection_route import collection_routes

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "gamehub.db"
app = Flask(__name__)
CORS(app)

app.register_blueprint(user_routes)
app.register_blueprint(auth_routes)
app.register_blueprint(report_routes)
app.register_blueprint(moderation_routes)

app.register_blueprint(friendship_routes)
app.register_blueprint(ranking_routes)
app.register_blueprint(forum_routes)
app.register_blueprint(review_routes)
app.register_blueprint(game_routes)
app.register_blueprint(upload_routes)
app.register_blueprint(collection_routes)


app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_PATH.as_posix()}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)


@app.get("/")
def index():
    return api_response(success_response(None, "GameHub is running"))


if __name__ == "__main__":
    app.run(debug=True)
