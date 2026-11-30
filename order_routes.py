from fastapi import APIRouter

order_router = APIRouter(prefix="/orders", tags=["Pedido"])

@order_router.get("/list")
async def pedidos():
  return {"mensagem": "Você acessou a rota de pedidos"}