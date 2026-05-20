from fastapi import FastAPI

from app.core.config import settings
from app.routes import health, products


app = FastAPI(
    title=settings.service_name,
    version=settings.version,
    description="Product service for catalog and inventory management.",
)

app.include_router(health.router)
app.include_router(products.router, prefix="/api/products", tags=["products"])
