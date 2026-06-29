from sqlalchemy.orm import Session

from app.models.chat_session import ChatSession
from app.models.chat_message import ChatMessage


class ChatRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_or_create_session(self, whatsapp_number: str) -> ChatSession:

        session = self.db.query(ChatSession).filter(
            ChatSession.whatsapp_number == whatsapp_number
        ).first()

        if session:
            return session

        session = ChatSession(
            whatsapp_number=whatsapp_number,
            current_state="GREETING"
        )

        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)

        return session

    def add_message(self, session_id: int, role: str, content: str):

        msg = ChatMessage(
            session_id=session_id,
            role=role,
            content=content
        )

        self.db.add(msg)
        self.db.commit()