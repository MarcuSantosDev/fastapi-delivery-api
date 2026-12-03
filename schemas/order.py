from pydantic import BaseModel

class OrderSchema(BaseModel):
  id_user:int

  class Config:
    from_atributes = True
