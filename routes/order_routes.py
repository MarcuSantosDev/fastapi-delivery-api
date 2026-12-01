from fastapi import APIRouter

order_router = APIRouter(prefix="/orders", tags=["Pedido"])

@order_router.get("/")
async def pedidos():
  return {"mensagem": "Você acessou a rota de pedidos"}

@order_router.get("")