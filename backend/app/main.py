from fastapi import FastAPI

from app.api.router import router as api_router

app = FastAPI(
    title="Smart Delivery API",
    description="API for managing deliveries, clients, and related entities.",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api")   
