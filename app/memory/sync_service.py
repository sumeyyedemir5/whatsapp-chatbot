from app.memory.redis_memory import RedisMemory
from app.repositories.conversation_repository import ConversationRepository
from app.repositories.order_repository import OrderRepository
from app.core.tracer import tracer

class MemorySyncService:

    def __init__(self):

        self.redis = RedisMemory()
        self.conversation_repo = ConversationRepository()
        self.order_repo = OrderRepository()


    # ----------------------------
    # SAVE FULL STATE (EVENTUAL CONSISTENCY)
    # ----------------------------

    def persist_state(self, session_id: str, state: dict):

        # 1. Redis update (fast)
        self.redis.set_session(session_id, state)

        tracer.trace(
            session_id,
            "memory_sync",
            {
                "state_keys": list(state.keys())
            }
        )

        # 2. Conversation log (Postgres)
        self.conversation_repo.save_message(
            session_id=session_id,
            message=state.get("user_message"),
            bot_response=state.get("bot_response")
        )

        # 3. Order persistence (if confirmed)
        if state.get("order_confirmed"):

            order_data = state.get("crm_payload") or {}

            self.order_repo.create_order(order_data)
