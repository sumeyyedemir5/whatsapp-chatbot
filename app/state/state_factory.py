from app.state.chat_state import (
    ChatState
)


def create_initial_state(
    whatsapp_number: str
) -> ChatState:

    return ChatState(
        whatsapp_number=whatsapp_number,
        user_message="",
        bot_response="",
        current_intent=None,
        current_step=None,
        customer_name=None,
        company_name=None,
        order_detail=None,
        order_address=None,
        phone_number=None,
        handover_requested=False
    )