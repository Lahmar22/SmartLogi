from fastapi import FastAPI

from app.api.router import router as api_router
from app.api.public_router import router as public_router

app = FastAPI(
    title="Smart Delivery API",
    description="API for managing deliveries, clients, and related entities.",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api")   
app.include_router(public_router)
