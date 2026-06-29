import json
from app.core.redis import redis_client


def send_to_agent(state):

    payload = {
        "whatsapp_number": state.get("whatsapp_number"),
        "customer_name": state.get("customer_name"),
        "company_name": state.get("company_name"),
        "phone_number": state.get("phone_number"),
        "order_detail": state.get("order_detail"),
        "order_address": state.get("order_address"),
        "order_id": state.get("order_id"),
        "summary": state.get("conversation_summary"),
        "status": "new"
    }

    redis_client.lpush(
        "sales:handover_queue",
        json.dumps(payload)
    )