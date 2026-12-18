from flask import Flask
from pathlib import Path
from database import db

from modules.user.user_route import user_routes
from modules.auth.auth_route import auth_routes
from modules.friendship.friendship_route import friendship_routes

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "gamehub.db"

app = Flask(__name__)

app.register_blueprint(user_routes)
app.register_blueprint(auth_routes)
app.register_blueprint(friendship_routes)

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DATABASE_PATH.as_posix()}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)


@app.get("/")
def index():
    return {"message": "GameHub is running"}


if __name__ == "__main__":
    app.run(debug=True)
