from typing import Dict, Any

from app.state.state_factory import create_initial_state


class StateManager:

    def __init__(self, conversation_service):
        self.conversation_service = conversation_service

    # ----------------------------
    # LOAD STATE
    # ----------------------------
    def load(self, whatsapp_number: str) -> Dict[str, Any]:

        if not whatsapp_number:
            return create_initial_state("unknown")

        state = self.conversation_service.load_state(whatsapp_number)

        if not state or not isinstance(state, dict):
            return create_initial_state(whatsapp_number)

        return state

    # ----------------------------
    # SAVE STATE
    # ----------------------------
    def save(self, whatsapp_number: str, state: dict) -> dict:

        if not whatsapp_number or not isinstance(state, dict):
            return state

        self.conversation_service.save_state(
            whatsapp_number,
            state
        )

        return state