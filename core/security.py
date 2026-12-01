from passlib.context import CryptContext
from models.user import User

bcrypt_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# Token JWT
def create_token(id_user):
    token = "afsa"  # Placeholder
    return token


# Autenticação
def auth_user(email, password, session):
    user = session.query(User).filter(
        User.email == email
    ).first()

    if not user:
        return False

    if not bcrypt_context.verify(password, user.password):
        return False

    return user