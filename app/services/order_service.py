"""
Order Service Layer (Business Logic)

This layer contains all business rules related to order processing.
It is independent from LangGraph and FastAPI layers.
"""

from datetime import datetime

from app.utils.validators import validate_phone, validate_name, validate_text
from app.core.tracer import tracer
from app.repositories.order_repository import OrderRepository


class OrderService:

    def __init__(self, repository: OrderRepository):
        self.repository = repository

    # ----------------------------
    # VALIDATION LOGIC
    # ----------------------------

    def validate_customer_name(self, name: str) -> bool:
        return validate_name(name)

    def validate_company_name(self, company: str) -> bool:
        return validate_text(company)

    def validate_order_detail(self, detail: str) -> bool:
        return validate_text(detail)

    def validate_address(self, address: str) -> bool:
        return validate_text(address)

    def validate_phone_number(self, phone: str) -> bool:
        return validate_phone(phone)

    # ----------------------------
    # CONFIRMATION LOGIC
    # ----------------------------

    def is_order_confirmed(self, message: str) -> bool:
        positive_answers = {
            "evet", "onay", "onaylıyorum", "tamam",
            "ok", "olur", "kesinlikle", "yes", "yep"
        }

        return message.lower().strip() in positive_answers

    # ----------------------------
    # ORDER NORMALIZATION
    # ----------------------------

    def normalize_order(self, state: dict) -> dict:
        return {
            "customer_name": (state.get("customer_name") or "").strip(),
            "company_name": (state.get("company_name") or "").strip(),
            "order_detail": (state.get("order_detail") or "").strip(),
            "order_address": (state.get("order_address") or "").strip(),
            "phone_number": (state.get("phone_number") or "").strip(),
            "whatsapp_number": state.get("whatsapp_number"),
            "order_date": datetime.utcnow(),
            "cargo_information": "Beklemede"
        }

    # ----------------------------
    # CRM PAYLOAD BUILDER
    # ----------------------------

    def build_crm_payload(self, state: dict) -> dict:
        return {
            "customer_name": state.get("customer_name"),
            "company_name": state.get("company_name"),
            "phone_number": state.get("phone_number"),
            "order_detail": state.get("order_detail"),
            "order_address": state.get("order_address"),
            "whatsapp_number": state.get("whatsapp_number"),
            "summary": state.get("conversation_summary"),
            "status": "new",
            "priority": "normal"
        }

    # ----------------------------
    # ORDER CREATION (DB LAYER)
    # ----------------------------

    def create_order(self, state: dict):

        order_data = self.normalize_order(state)

        order = self.repository.create_order(order_data)

        tracer.trace(
            session_id=state.get("whatsapp_number"),
            event_type="order_saved",
            data={
                "order_id": order.customer_id,  # 🔥 IMPORTANT FIX
                "customer_name": order.customer_name
            }
        )

        return order

    # ----------------------------
    # HIGH LEVEL FLOW (CONFIRMATION)
    # ----------------------------

    def process_order_confirmation(self, state: dict, message: str) -> dict:

        is_confirmed = self.is_order_confirmed(message)

        tracer.trace(
            session_id=state.get("whatsapp_number"),
            event_type="order_confirmation",
            data={
                "value": message,
                "confirmed": is_confirmed
            }
        )

        # ❌ NOT CONFIRMED
        if not is_confirmed:
            return {
                "order_confirmed": False,
                "current_step": "order_cancelled",
                "bot_response": "❌ Sipariş onaylanmadı. Süreç sonlandırıldı."
            }

        # ✅ CONFIRMED → SAVE ORDER
        order = self.create_order(state)

        crm_payload = self.build_crm_payload(state)

        tracer.trace(
            session_id=state.get("whatsapp_number"),
            event_type="order_completed",
            data={
                "order_id": order.customer_id,
                "crm_payload": crm_payload
            }
        )

        return {
            "order_confirmed": True,
            "order_id": order.customer_id,
            "crm_payload": crm_payload,
            "current_step": "order_completed",
            "bot_response": f"✅ Siparişiniz alındı. Sipariş No: {order.customer_id}"
        }