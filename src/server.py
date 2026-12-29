from fastapi import FastAPI
from src.order_router import router
from src.auth_router import auth_router

app = FastAPI()

app.include_router(router)
app.include_router(auth_router)


