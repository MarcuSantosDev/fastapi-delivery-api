from fastapi import Depends, HTTPException
from passlib.context import CryptContext
from database.dependencies import get_session
from exceptions.user_exceptions import InvalidCredentialsException, ResourceNotFoundException
from models.user import User
from core.config import SECRET_KEY,JWT_ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES
from jose import jwt,JWTError
from datetime import datetime, timedelta, timezone
from database.dependencies import get_session
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

bcrypt_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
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
def create_token(id_user, token_expiration=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    expire = datetime.now(timezone.utc) + token_expiration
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

def verify_token(
    # Extrai o token do header Authorization e obtém a sessão do banco de dados
    token: str = Depends(oauth2_scheme),
    session: Session = Depends(get_session)
):
    # Extrair o id do usuário do token
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[JWT_ALGORITHM])

        user_id = int(payload.get("sub"))

        if user_id is None:
            raise HTTPException(status_code=401,detail="Acesso negado")

    except JWTError:
        raise HTTPException(status_code=401,detail="Acesso negado")

    user = session.query(User).filter(User.id == int(user_id)).first()

    if not user:
        raise ResourceNotFoundException()

    return user