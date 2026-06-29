from sqlalchemy.orm import Session

from app.models.conversation_state import ConversationState


class ConversationRepository:

    def __init__(self, db: Session):
        self.db = db

    # ----------------------------
    # GET STATE
    # ----------------------------
    def get_state(self, whatsapp_number: str):

        if not whatsapp_number:
            return None

        return (
            self.db.query(ConversationState)
            .filter(
                ConversationState.whatsapp_number == whatsapp_number
            )
            .first()
        )

    # ----------------------------
    # SAVE STATE (UPSERT)
    # ----------------------------
    def save_state(self, whatsapp_number: str, state: dict):

        if not whatsapp_number or not isinstance(state, dict):
            return None

        existing = self.get_state(whatsapp_number)

        # ------------------------
        # UPDATE
        # ------------------------
        if existing:
            existing.state_data = state

            self.db.commit()
            self.db.refresh(existing)

            return existing

        # ------------------------
        # INSERT
        # ------------------------
        conversation = ConversationState(
            whatsapp_number=whatsapp_number,
            state_data=state
        )

        self.db.add(conversation)
        self.db.commit()
        self.db.refresh(conversation)

        return conversation