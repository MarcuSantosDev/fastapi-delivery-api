from sqlalchemy import Column, String , Integer, Boolean, Float, ForeignKey
from database.connection import Base

 

# Criar as classes/tabelas
class User(Base):
  __tablename__ = "users"
  id = Column("id", Integer, nullable=False, primary_key=True, autoincrement=True)
  name = Column("name", String)
  email = Column("email",String, nullable=False)
  password = Column("password", String)
  active = Column("active", Boolean)
  admin = Column("admin", Boolean, default=False)

  def __init__(self,name,email,password,active,admin):
    self.name = name 
    self.email = email  
    self.password = password  
    self.active = active
    self.admin = admin

 
 