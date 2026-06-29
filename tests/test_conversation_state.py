from app.database.session import SessionLocal

from app.repositories.conversation_repository import (
    ConversationRepository
)

db = SessionLocal()

repo = ConversationRepository(db)

repo.save_state(
    "905551112233",
    {
        "current_step": "customer_name"
    }
)

state = repo.get_state(
    "905551112233"
)

print(state.state_data)

db.close()