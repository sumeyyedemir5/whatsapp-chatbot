from datetime import datetime

from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import DateTime

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.database import Base


class Order(Base):

    __tablename__ = "orders"

    customer_id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    customer_name: Mapped[str] = mapped_column(
        String(255)
    )

    company_name: Mapped[str] = mapped_column(
        String(255)
    )

    order_date: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )

    order_detail: Mapped[str] = mapped_column(
        Text
    )

    order_address: Mapped[str] = mapped_column(
        Text
    )

    phone_number: Mapped[str] = mapped_column(
        String(50)
    )

    whatsapp_number: Mapped[str] = mapped_column(
        String(30)
    )
    
    sales_representative: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    cargo_information: Mapped[str] = mapped_column(
        String(255),
        default="Beklemede"
    )