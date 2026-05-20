from fastapi import FastAPI

from app.core.config import settings
from app.routes import health, orders


app = FastAPI(
    title=settings.service_name,
    version=settings.version,
    description="Order service for creating and listing customer orders.",
)

app.include_router(health.router)
app.include_router(orders.router, prefix="/api/orders", tags=["orders"])
