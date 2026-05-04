from fastapi import FastAPI
from app.routers import prices

app = FastAPI()

app.include_router(prices.router)