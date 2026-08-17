# import bcrypt


# def hash_password(password: str, cost_factor: int = 12) -> str:
#     # chuyển đổi về dạng byte
#     password_byte = password.encode("utf-8")
#     # muối ngẫu nhiên
#     salt = bcrypt.gensalt(rounds=cost_factor)

#     # băm mk
#     hashed_password = bcrypt.hashpw(password_byte, salt)
#     # Chuyển kết quả từ dạng byte về chuỗi str để lưu vào database
#     return hashed_password.decode("utf-8")



import bcrypt
import jwt
import os
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"


def hash_password(password: str, cost_factor: int = 12) -> str:
    password_byte = password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=cost_factor)

    hashed_password = bcrypt.hashpw(password_byte, salt)

    return hashed_password.decode("utf-8")


def verify_password(password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


def create_access_token(username: str):
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=30)

    payload = {
        "sub": username,
        "iat": int(now.timestamp()),
        "exp": int(expire.timestamp())
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


def verify_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except jwt.ExpiredSignatureError:
        return None

    except jwt.InvalidTokenError:
        return None