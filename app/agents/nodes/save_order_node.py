from langchain_core.runnables import RunnableConfig
from app.state.chat_state import ChatState


def save_order_node(state: ChatState, config: RunnableConfig) -> ChatState:

    order_service = config["configurable"].get("order_service")

    if not order_service:
        return {
            **state,
            "bot_response": "Order service bulunamadı."
        }

    if not state.get("order_confirmed"):
        return {
            **state,
            "bot_response": "❌ Sipariş kaydedilmedi."
        }

    try:
        order = order_service.create_order(state)

        return {
            **state,
            "order_id": order.customer_id,  
            "current_step": "order_completed",
            "bot_response": f"✅ Sipariş oluşturuldu. ID: {order.customer_id}"
        }

    except Exception as e:
        return {
            **state,
            "bot_response": f"❌ Sipariş kaydedilemedi: {str(e)}"
        }