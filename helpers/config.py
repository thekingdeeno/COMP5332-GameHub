import os
from dotenv import load_dotenv

load_dotenv()

sqlite_config = {
    "dbFile" : os.getenv("SQLITE_PATH", "gamehub.db")
}

jwt_config = {
    "jwt_secret" : os.environ["JWT_SECRET"]
}

cloudinary_config = {
    "cloud_name": os.getenv("CLOUDINARY_CLOUD_NAME"),
    "api_key": os.getenv("CLOUDINARY_API_KEY"),
    "api_secret": os.getenv("CLOUDINARY_API_SECRET"),
}
