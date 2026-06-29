from app.repositories.chat_repository import ChatRepository


class ChatService:

    def __init__(self, chat_repo: ChatRepository):
        self.chat_repo = chat_repo

    def init_session(self, whatsapp_number: str):

        return self.chat_repo.get_or_create_session(
            whatsapp_number
        )

    def log_user_message(self, session_id: int, message: str):

        self.chat_repo.add_message(
            session_id=session_id,
            role="user",
            content=message
        )

    def log_bot_message(self, session_id: int, message: str):

        self.chat_repo.add_message(
            session_id=session_id,
            role="bot",
            content=message
        )