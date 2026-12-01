from sqlalchemy import Column, String , Integer, Boolean, Float, ForeignKey
from database.connection import Base

class OrderItems(Base):
  __tablename__ = "order_items"

  id = Column(Integer, primary_key=True, autoincrement=True)
  quantity = Column("quantity", Integer)
  flavor = Column("flavor", String)
  size = Column("size", String)
  unit_price = Column("unit_price", Float)
  order_id = Column(Integer, ForeignKey("orders.id"))

  def __init__(self,quantity,flavor,size,unit_price,order_id):
    self.quantity = quantity
    self.flavor = flavor
    self.size = size
    self.unit_price = unit_price
    self.order_id = order_id