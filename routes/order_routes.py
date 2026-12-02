from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.dependencies import get_session
from core.security import verify_token
from models.user import User
from schemas.order import OrderSchemas
from models.order import Order
from exceptions.order_exceptions import OrderNotFoundException
 

order_router = APIRouter(prefix="/orders", tags=["Pedido"],dependencies=[Depends(verify_token)])
@order_router.get("/")
async def pedidos():
  return {"mensagem": "Você acessou a rota de pedidos"}

@order_router.post("/order")
async def create_order(order_schema:OrderSchemas, session: Session= Depends(get_session)):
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
    "mensagem": f'Pedido número {order_id} cancelado',
    "pedido": order
  }