from fastapi import FastAPI
from routes.auth_routes import auth_router
from routes.order_routes import order_router
from exceptions.handlers import register_exception_handlers
from database.connection import Base,db

from models.user import User
from models.order import Order
from models.order_item import OrderItem

Base.metadata.create_all(bind=db)

app = FastAPI()

register_exception_handlers(app)

app.include_router(auth_router)
app.include_router(order_router)

 


