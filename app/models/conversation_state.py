from datetime import datetime

from sqlalchemy import String
from sqlalchemy import JSON
from sqlalchemy import DateTime

from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.database.database import Base


class ConversationState(Base):

    __tablename__ = "conversation_states"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    whatsapp_number: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        index=True
    )

    state_data: Mapped[dict] = mapped_column(
        JSON
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )