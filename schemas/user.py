from pydantic import BaseModel
from typing import Optional

class UserSchema(BaseModel):
  name:str
  email:str
  password:str
  active:Optional[bool]
  admin:Optional[bool]

  class Config:
    from_atributes = True # Passa a ser interpretado como um ORM

class LoginSchema(BaseModel):
  email:str
  password:str

  class Config:
      from_atributes = True