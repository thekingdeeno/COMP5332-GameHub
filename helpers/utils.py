import hashlib
import hmac
import os


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=16384, r=8, p=1)
    return f"{salt.hex()}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    salt_hex, digest_hex = stored_hash.split("$", 1)
    salt = bytes.fromhex(salt_hex)
    expected = bytes.fromhex(digest_hex)
    actual = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=16384, r=8, p=1)
    return hmac.compare_digest(actual, expected)


def success_response(data=None, message="Success", status_code=200):
    return {
        "status": True,
        "data": data,
        "message": message,
        "statusCode": status_code,
    }


def error_response(error, message, status_code=400, field=None):
    return {
        "status": False,
        "error": error,
        "message": message,
        "field": field,
        "statusCode": status_code,
    }


def api_response(result: dict):
    status_code = result.get("statusCode")
    if status_code is None:
        status_code = 200 if result.get("status") is True else 400
    return result, status_code