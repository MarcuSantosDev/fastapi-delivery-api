from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.dependencies import get_session
from core.security import verify_token
from models.order import Order
from models.order_item import OrderItem
from models.user import User
from schemas.order import OrderSchema
from schemas.order_item import OrderItemSchema
from models.order import Order
from exceptions.order_exceptions import OrderNotFoundException
 

order_router = APIRouter(prefix="/orders", tags=["Pedido"],dependencies=[Depends(verify_token)])
@order_router.get("/")
async def orders(user:User= Depends(verify_token),session:Session=Depends(get_session)):
  if user.admin  == False:
    raise HTTPException(status_code=403,detail="Você não tem autorização para essa rota")
  else:
    orders = session.query(Order).all()
  
  return {"orders": orders}

@order_router.post("/order")
async def create_order(order_schema:OrderSchema, session: Session= Depends(get_session)):
  new_order = Order(user_id = order_schema.id_user)
  session.add(new_order)
  session.commit()
  return {"mensagem": f"Pedido criado com sucesso. Id do pedido: {new_order.id}"}

@order_router.post("/cancel/{order_id}")
async def cancel_order(order_id:int, session:Session=Depends(get_session),user:User=Depends(verify_token)):
  # usuario.admin = True
  # usuario.id = order.user
  order = session.query(Order).filter(Order.id == order_id).first()
   
  if not order:
    raise OrderNotFoundException()  
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=403, detail="Você não tem autorização para fazer essa modificação")
  order.status = "canceled" 
  session.commit()
  return{
    "mensagem": f'Pedido número {order.id} cancelado', # {order_id} obriga o pedido ser carregado após o commit()
    "pedido": order
  }

@order_router.post("/order/add-item/{order_id}")
async def add_item_order(order_id:int,
                         order_item_schema:OrderItemSchema,
                         session:Session=Depends(get_session),
                         user:User=Depends(verify_token)):
  
  order = session.query(Order).filter(Order.id==order_id).first()
  if not order:
    raise HTTPException(status_code=400,detail="Pedido não existente")
  if not user.admin and user.id != order.user_id:
    raise HTTPException(status_code=403, detail="Você não tem autorização para fazer essa modificação")
  order_item = OrderItem(order_item_schema.quantity,
                         order_item_schema.flavor,
                         order_item_schema.size,
                         order_item_schema.unit_price,
                         order_id)
  session.add(order_item)
  order.calculate_order_total()
  session.commit()
  return{
    "mensage": "Item criado com sucesso",
     "order_id": order_item.id,
     "order_price": order.price
  }
