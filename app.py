from flask import Flask
from modules import register_blueprints

app = Flask(__name__)
register_blueprints(app)


@app.get("/")
def index():
    return {"message": "GameHub is running"}

# @app.get("/health")
# def health():
#     return {"status": "ok"}

if __name__ == "__main__":
    app.run(debug=True)