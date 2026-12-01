from fastapi import FastAPI
from routes.auth_routes import auth_router
from routes.order_routes import order_router
from exceptions.handlers import register_exception_handlers

app = FastAPI()

register_exception_handlers(app)

app.include_router(auth_router)
app.include_router(order_router)

 


