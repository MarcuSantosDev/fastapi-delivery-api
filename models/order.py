from sqlalchemy import Column, String , Integer, Boolean, Float, ForeignKey
from database.connection import Base

class Order(Base):
  __tablename__ = "orders"

  ORDER_STATUS = (
      ("pending", "PENDING"),
      ("canceled", "CANCELED"),
      ("finished", "FINISHED")
  )

  id = Column("id", Integer, autoincrement=True, primary_key=True)
  status = Column("status", String)
  user_id = Column(Integer, ForeignKey("users.id"))
  price = Column("price", Float) 
  # itens = 

  def __init__(self,user_id,status="pending",price=0):
    self.status = status
    self.user_id = user_id
    self.price = price