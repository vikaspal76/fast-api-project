from jose import jwt
from app.core.config import setting
from datetime import datetime, timedelta, timezone
# Function 1: Create JWT token
def create_token(data: dict,expire_minute=30):
    payload = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=expire_minute
    )
    payload.update({"exp": expire})

    token = jwt.encode(
        payload,
        setting.JWT_SECERET_KEY,
        algorithm=setting.JWT_ALGO
    )
    return token


# Function 2: Verify JWT token
def verify_token(token: str):
    try:
        payload = jwt.decode(
            token,
            setting.JWT_SECERET_KEY,
            algorithms=[setting.JWT_ALGO],
            options={"require": ["exp"]}
        )

        return payload

    except jwt.ExpiredSignatureError:
        return None

    except jwt.InvalidTokenError:
        return None