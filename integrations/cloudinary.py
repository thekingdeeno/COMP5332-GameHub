import io
import time

import cloudinary as cloudinary_sdk
import cloudinary.uploader
import cloudinary.utils

from helpers.config import cloudinary_config

cloudinary_sdk.config(**cloudinary_config, secure=True)

LOG_PREFIX = "[cloudinary]"
ROOT_FOLDER = "game-hub"

# Dont worry about this function... uploads will be handled on the frontend via a token request
def upload(file, destination_file_name: str, destination_file_path: str):
    try:
        if isinstance(file, (bytes, bytearray)):
            file = io.BytesIO(file)

        data = cloudinary.uploader.upload(
            file,
            public_id=destination_file_name,
            folder=f"{ROOT_FOLDER}/{destination_file_path}",
            secure=True,
        )

        return {
            "url": data.get("secure_url"),
            "name": data.get("display_name"),
            "path": data.get("public_id"),
            "fileType": data.get("resource_type"),
            "fileFormat": data.get("format"),
            "fileName": data.get("original_filename"),
        }
    except Exception as e:
        print(f"{LOG_PREFIX} upload: {e}")
        return {"status": False, "message": str(e)}


def delete(path: str, resource_type: str = "image"):
    try:
        response = cloudinary.uploader.destroy(path, resource_type=resource_type)
        print(f"{LOG_PREFIX} delete: {response}")
        return response
    except Exception as e:
        print(f"{LOG_PREFIX} delete: {e}")
        return {"status": False, "message": str(e)}


def create_upload_signature(public_id: str):
    try:
        return cloudinary.utils.api_sign_request(
            {
                "timestamp": round(time.time()),
                "eager": "",
                "public_id": public_id,
            },
            cloudinary_config["api_secret"],
        )
    except Exception as e:
        print(f"{LOG_PREFIX} create_upload_signature: {e}")
        return None
