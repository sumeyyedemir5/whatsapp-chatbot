from app.database.session import SessionLocal
from app.repositories.order_repository import OrderRepository

db = SessionLocal()

repo = OrderRepository(db)

order = repo.create_order(
    {
        "customer_name": "Test User",
        "company_name": "Test Company",
        "order_detail": "Bosch XR100 - 5 Adet",
        "order_address": "Istanbul",
        "phone_number": "5551112233",
        "cargo_information": "Beklemede"
    }
)

print(order.customer_id)
print(order.customer_name)

db.close()