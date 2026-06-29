from fastapi import APIRouter, Depends, Form
from sqlalchemy.orm import Session

from twilio.twiml.messaging_response import MessagingResponse

from app.core.tracer import tracer
from app.core.dependencies import (
    get_db,
    get_agent_service,
    get_conversation_service
)

from app.agents.state_manager import StateManager


router = APIRouter(
    prefix="/whatsapp",
    tags=["WhatsApp"]
)


@router.post("/webhook")
async def whatsapp_webhook(
    Body: str = Form(...),
    From: str = Form(...),
    db: Session = Depends(get_db)
):

    body = Body
    from_ = From

    # ----------------------------
    # 1. TRACE START (ENTRY POINT)
    # ----------------------------
    tracer.trace(
        session_id=from_,
        event_type="request_start",
        data={"message": body}
    )

    # ----------------------------
    # SERVICES INIT
    # ----------------------------
    conversation_service = get_conversation_service(db)
    agent_service = get_agent_service()

    state_manager = StateManager(conversation_service)

    # ----------------------------
    # LOAD STATE
    # ----------------------------
    state = state_manager.load(from_)
    state["user_message"] = body
    state["whatsapp_number"] = from_

    # ----------------------------
    # AGENT EXECUTION (LANGGRAPH)
    # ----------------------------
    result = agent_service.process(state)

    # ----------------------------
    # SAVE STATE
    # ----------------------------
    state_manager.save(from_, result)

    # ----------------------------
    # TRACE END (OUTPUT)
    # ----------------------------
    tracer.trace(
        session_id=from_,
        event_type="request_end",
        data={
            "response": result.get("bot_response"),
            "intent": result.get("current_step"),
            "handover": result.get("handover_requested", False)
        }
    )

    # ----------------------------
    # TWILIO RESPONSE
    # ----------------------------
    response = MessagingResponse()
    response.message(result["bot_response"])

    return str(response)