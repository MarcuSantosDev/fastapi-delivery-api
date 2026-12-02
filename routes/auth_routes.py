from datetime import timedelta
from os import access

from fastapi import APIRouter,Depends ,HTTPException
from models.user import User 
from database.dependencies import get_session
from sqlalchemy.orm import Session
from schemas.user import UserSchema, LoginSchema
from core.security import bcrypt_context,create_token,auth_user, verify_token,oauth2_scheme
from exceptions.user_exceptions import EmailAlreadyRegisteredException
from fastapi.security import OAuth2PasswordRequestForm

auth_router = APIRouter(prefix="/auth", tags = ["auth"])

@auth_router.get("/")
async def autenticar():
  return ""

@auth_router.post("/register")
async def register(user_schema:UserSchema , session: Session = Depends(get_session),authenticated_user:User=Depends(verify_token)):
   if not authenticated_user.admin:
      user_schema

   user = session.query(User).filter(User.email==user_schema.email).first()
   if(user):
      raise EmailAlreadyRegisteredException()

   if user_schema.admin and not authenticated_user.admin:
      raise HTTPException(status_code=403,detail="Somente administradores podem criar contas admin")
 
   hashed_password = bcrypt_context.hash(user_schema.password)
   new_user = User(user_schema.name,user_schema.email,hashed_password, user_schema.active, user_schema.admin)
   session.add(new_user)
   session.commit()
   return {"mensagem": f'"usuário cadastrado com sucesso {user_schema.email}"'}

@auth_router.post("/login")
async def login(login_schema:LoginSchema, session: Session = Depends(get_session)):
   user = auth_user(login_schema.email,login_schema.password,session)
   access_token = create_token(user.id)
   refresh_token = create_token(user.id,token_expiration=timedelta(days=7))
   return {"access_token": access_token,
           "refresh_token": refresh_token,
           "token_type": "Bearer"}

# Endpoint de autenticação OAuth2 utilizado pelo formulário de login do Swagger
@auth_router.post("/login-form")
async def login(fast_form:OAuth2PasswordRequestForm=Depends(), session: Session = Depends(get_session)):
   user = auth_user(fast_form.username,fast_form.password,session)
   access_token = create_token(user.id)
   return {"access_token": access_token,
           "token_type": "Bearer"}

@auth_router.get("/refresh")
async def use_refresh_token(
    user: User = Depends(verify_token)
):
    access_token = create_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "Bearer"
    }