from fastapi import APIRouter,Depends,HTTPException
from models.user import User 
from database.dependencies import get_session
from sqlalchemy.orm import Session
from main import bcrypt_context
from schemas.user import UserSchema

auth_router = APIRouter(prefix="/auth", tags = ["auth"])

@auth_router.get("/")
async def autenticar():
  return ""

@auth_router.post("/register")
async def register(user_schema:UserSchema , session: Session = Depends(get_session)):
   user = session.query(User).filter(User.email==user_schema.email).first()
   if(user):
     raise HTTPException(status_code=400, detail="E-mail do usuário ja cadastrado")
   else:
      hashed_password = bcrypt_context.hash(user_schema.password)
      new_user = User(user_schema.name,user_schema.email,hashed_password, user_schema.active, user_schema.admin)
      session.add(new_user)
      session.commit()
      return {"mensagem": f'"usuário cadastrado com sucesso {user_schema.email}"'}
