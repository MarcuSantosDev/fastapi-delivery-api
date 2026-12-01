from fastapi import APIRouter, Depends 
from sqlalchemy.orm import Session
from database.dependencies import get_session
from schemas.order import OrderSchemas
from models.order import Order

order_router = APIRouter(prefix="/orders", tags=["Pedido"])
@order_router.get("/")
async def pedidos():
  return {"mensagem": "Você acessou a rota de pedidos"}

@order_router.post("/order")
async def create_order(order_schema:OrderSchemas, session: Session= Depends(get_session)):
  new_order = Order(user_id = order_schema.id_user)
  session.add(new_order)
  session.commit()
  return {"mensagem": f"Pedido criado com sucesso. Id do pedido: {new_order.id}"}