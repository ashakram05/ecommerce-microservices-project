from fastapi import FastAPI

from app.core.config import settings
from app.routes import health, users


app = FastAPI(
    title=settings.service_name,
    version=settings.version,
    description="User service for registration, login, and user listing.",
)

app.include_router(health.router)
app.include_router(users.router, prefix="/api/users", tags=["users"])
