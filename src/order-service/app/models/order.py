from datetime import datetime, timezone
from uuid import uuid4

from pydantic import BaseModel, Field


class OrderItem(BaseModel):
    product_id: str
    quantity: int
    unit_price: float


class Order(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    user_id: str
    items: list[OrderItem]
    status: str = "pending"
    total_amount: float
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
