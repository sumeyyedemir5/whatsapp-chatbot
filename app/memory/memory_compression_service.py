from app.memory.conversation_summarizer import ConversationSummarizer
from app.repositories.chat_repository import ChatRepository


class MemoryCompressionService:

    def __init__(self):

        self.summarizer = ConversationSummarizer()
        self.chat_repo = ChatRepository()


    def compress_if_needed(self, session_id: str):

        messages = self.chat_repo.get_messages(session_id)

        if len(messages) < 20:
            return None

        summary = self.summarizer.summarize(messages)

        self.chat_repo.save_summary(session_id, summary)

        return summary
