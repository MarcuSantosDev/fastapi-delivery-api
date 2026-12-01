from fastapi import APIRouter,Depends 
from models.user import User 
from database.dependencies import get_session
from sqlalchemy.orm import Session
from schemas.user import UserSchema, LoginSchema
from core.security import bcrypt_context,create_token,auth_user
from exceptions.user_exceptions import EmailAlreadyRegisteredException
auth_router = APIRouter(prefix="/auth", tags = ["auth"])

@auth_router.get("/")
async def autenticar():
  return ""

@auth_router.post("/register")
async def register(user_schema:UserSchema , session: Session = Depends(get_session)):
   user = session.query(User).filter(User.email==user_schema.email).first()
   if(user):
      raise EmailAlreadyRegisteredException()
 
   hashed_password = bcrypt_context.hash(user_schema.password)
   new_user = User(user_schema.name,user_schema.email,hashed_password, user_schema.active, user_schema.admin)
   session.add(new_user)
   session.commit()
   return {"mensagem": f'"usuário cadastrado com sucesso {user_schema.email}"'}

@auth_router.post("/login")
async def login(login_schema:LoginSchema, session: Session = Depends(get_session)):
   user = auth_user(login_schema.email,login_schema.password,session)
   encoded_token = create_token(user.id)
   return {"access_token": encoded_token,
           "token_type": "Bearer"}