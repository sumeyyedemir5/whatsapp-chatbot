from typing import Generator

from sqlalchemy.orm import Session

from app.database.session import SessionLocal

from app.repositories.order_repository import OrderRepository
from app.repositories.chat_repository import ChatRepository

from app.services.order_service import OrderService
from app.services.chat_service import ChatService

from app.repositories.conversation_repository import ConversationRepository
from app.services.conversation_service import ConversationService
    


def get_db() -> Generator:

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def get_order_repository(
    db: Session
):

    return OrderRepository(db)


def get_chat_repository(
    db: Session
):

    return ChatRepository(db)


def get_order_service(
    db: Session
):

    repository = OrderRepository(db)

    return OrderService(repository)


def get_chat_service(
    db: Session
):

    repository = ChatRepository(db)

    return ChatService(repository)

def get_conversation_service(
    db: Session
):
    
    repo = ConversationRepository(db)

    return ConversationService(repo)

def get_agent_service():
    from app.services.agent_service import AgentService
    return AgentService()

def get_order_repository(
    db: Session
) -> OrderRepository:

    return OrderRepository(db)


def get_order_service(
    db: Session
) -> OrderService:

    repository = get_order_repository(db)

    return OrderService(repository)