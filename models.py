from sqlalchemy import create_engine, Column, String , Integer, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base
from sqlalchemy_utils.types import ChoiceType

# Cria a conexão com o banco
db = create_engine("sqlite:///DB.sql3.db")

# Cria a base do banco de dados
Base = declarative_base()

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
# Executa as criações dos metadados do seu banco 