from typing import Optional, Dict, Any

from app.repositories.conversation_repository import ConversationRepository


class ConversationService:

    def __init__(self, repository: ConversationRepository):
        self.repository = repository

    # ----------------------------
    # LOAD STATE
    # ----------------------------
    def load_state(self, whatsapp_number: str) -> Optional[Dict[str, Any]]:

        if not whatsapp_number:
            return None

        state_row = self.repository.get_state(whatsapp_number)

        if not state_row:
            return None

        # DB model → dict güvenli dönüş
        if hasattr(state_row, "state_data"):
            return state_row.state_data

        return None

    # ----------------------------
    # SAVE STATE
    # ----------------------------
    def save_state(self, whatsapp_number: str, state: dict):

        if not whatsapp_number or not isinstance(state, dict):
            return None

        return self.repository.save_state(
            whatsapp_number,
            state
        )