from fastapi import FastAPI
from dotenv import load_dotenv
import os

app = FastAPI()

from routes.auth_routes import auth_router
from routes.order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

 


