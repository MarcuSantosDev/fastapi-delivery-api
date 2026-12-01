from passlib.context import CryptContext
from exceptions.user_exceptions import InvalidCredentialsException
from models.user import User
from core.config import SECRET_KEY,JWT_ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES
from jose import jwt,JWTError
from datetime import datetime, timedelta, timezone

bcrypt_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# Autenticação
def auth_user(email, password, session):
    user = session.query(User).filter(
        User.email == email
    ).first()

    if not user:
        raise InvalidCredentialsException()

    if not bcrypt_context.verify(password, user.password):
        raise InvalidCredentialsException()

    return user

# Token JWT
def create_token(id_user):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(id_user),
        "exp": expire
    }

    encoded_token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

    return encoded_token