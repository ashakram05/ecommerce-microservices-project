from fastapi import APIRouter, status

from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate, OrderResponse
from app.storage import orders_by_id


router = APIRouter()


@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate) -> Order:
    items = [
        OrderItem(
            product_id=item.product_id,
            quantity=item.quantity,
            unit_price=item.unit_price,
        )
        for item in payload.items
    ]
    total_amount = sum(item.quantity * item.unit_price for item in items)
    order = Order(user_id=payload.user_id, items=items, total_amount=total_amount)
    orders_by_id[order.id] = order
    return order


@router.get("", response_model=list[OrderResponse])
def get_orders() -> list[Order]:
    return list(orders_by_id.values())
