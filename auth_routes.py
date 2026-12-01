from fastapi import APIRouter,Depends
from models import User 
from dependencies import get_session
from sqlalchemy.orm import Session
from main import bcrypt_context

auth_router = APIRouter(prefix="/auth", tags = ["auth"])

@auth_router.get("/")
async def autenticar():
  return ""

@auth_router.post("/register")
async def register(email:str,password:str, name:str, session: Session = Depends(get_session)):
   user = session.query(User).filter(User.email==email).first()
   if(user):
     return {"mensagem": "já existe um usuário com esse email"}
   else:
      hashed_password = bcrypt_context.hash(password)
      new_user = User(name,email,hashed_password)
      session.add(new_user)
      session.commit()
      return {"mensagem": "usuário cadastrado com sucesso"}
