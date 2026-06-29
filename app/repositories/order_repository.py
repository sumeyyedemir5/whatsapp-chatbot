from sqlalchemy.orm import Session

from app.models.order import Order


class OrderRepository:

    def __init__(self, db: Session):

        self.db = db

    def create_order(
        self,
        order_data: dict
    ) -> Order:

        order = Order(**order_data)

        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)

        return order

    def get_order_by_id(
        self,
        customer_id: int
    ) -> Order | None:

        return (
            self.db.query(Order)
            .filter(Order.customer_id == customer_id)
            .first()
        )

    def get_orders_by_phone(
        self,
        phone_number: str
    ) -> list[Order]:

        return (
            self.db.query(Order)
            .filter(Order.phone_number == phone_number)
            .all()
        )