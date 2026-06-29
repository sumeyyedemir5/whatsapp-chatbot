from typing import TypedDict, Optional
from sqlalchemy.orm import Session


class ChatState(TypedDict):

    whatsapp_number: str
    user_message: str
    bot_response: str

    current_intent: Optional[str]
    current_step: Optional[str]

    customer_name: Optional[str]
    company_name: Optional[str]
    order_detail: Optional[str]
    order_address: Optional[str]
    phone_number: Optional[str]

    order_confirmed: Optional[bool]

    handover_requested: bool

    db: Session   