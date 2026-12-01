from pydantic import BaseModel

class OrderSchemas(BaseModel):
  id_user:int

  class Config:
    from_atributes = True
