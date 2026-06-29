"""
End-to-End Order Flow Test
"""

from app.services.agent_service import AgentService
from app.state.chat_state import ChatState
from app.database.session import SessionLocal
from app.agents.state_manager import StateManager
from app.services.conversation_service import ConversationService
from app.repositories.conversation_repository import ConversationRepository

def run_order_flow_test():

    
    print("\n🚀 STARTING END-TO-END ORDER FLOW TEST\n")
    db = SessionLocal()

    conversation_repository = ConversationRepository(db)

    conversation_service = ConversationService(
        conversation_repository
    )

    print("REPO TYPE:", type(conversation_service.repository))

    state_manager = StateManager(conversation_service)
    agent_service = AgentService()

    user_id = "test_user_001"

    # ----------------------------
    # INITIAL STATE
    # ----------------------------
    state = state_manager.load(user_id)
    state["whatsapp_number"] = user_id
    state["current_intent"] = "order"   
    state["current_step"] = None
    
    test_messages = [
        ("1", "greeting/order start"),
        ("Ahmet Yılmaz", "customer_name"),
        ("ABC Makina", "company_name"),
        ("Bosch XR100 - 5 Adet", "order_detail"),
        ("İstanbul Kadıköy", "order_address"),
        ("05551112233", "phone_number"),
        ("evet", "confirmation"),
    ]

    # ----------------------------
    # FLOW TEST LOOP
    # ----------------------------
    for msg, step_name in test_messages:

        print(f"\n📩 INPUT: {msg} ({step_name})")

        state["user_message"] = msg

        result = agent_service.process(state)

        state_manager.save(user_id, result)

        print(f"🤖 RESPONSE: {result.get('bot_response')}")
        print(f"📍 STEP: {result.get('current_step')}")

        state = result

    # ----------------------------
    # FINAL ASSERTIONS
    # ----------------------------
    print("\n🧪 FINAL VALIDATION\n")

    assert state.get("order_confirmed") is True, "Order NOT confirmed!"

    assert "order_id" in state, "Order NOT saved!"

    print("✅ ORDER FLOW SUCCESSFUL")

    print(f"🧾 ORDER ID: {state.get('order_id')}")

    db.close()


if __name__ == "__main__":
    run_order_flow_test()