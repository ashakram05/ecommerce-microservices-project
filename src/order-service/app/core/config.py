import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    service_name: str = os.getenv("SERVICE_NAME", "order-service")
    version: str = os.getenv("SERVICE_VERSION", "1.0.0")
    environment: str = os.getenv("ENVIRONMENT", "development")
    port: int = int(os.getenv("PORT", "8003"))
    product_service_url: str = os.getenv("PRODUCT_SERVICE_URL", "http://localhost:8002")
    notification_service_url: str = os.getenv(
        "NOTIFICATION_SERVICE_URL", "http://localhost:8004"
    )


settings = Settings()
