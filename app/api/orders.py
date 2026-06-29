from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.core.dependencies import (
    get_db,
    get_order_service
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    service = get_order_service(db)

    order = service.get_order(order_id)

    if not order:
        return {
            "message": "Order not found"
        }

    return {
        "customer_id": order.customer_id,
        "customer_name": order.customer_name
    }