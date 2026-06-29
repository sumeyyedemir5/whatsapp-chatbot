from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db, get_agent_service
from app.agents.state_manager import StateManager

router = APIRouter(prefix="/debug", tags=["Debug"])


@router.post("/test-order-flow")
async def test_order_flow(db: Session = Depends(get_db)):

    agent_service = get_agent_service()
    state_manager = StateManager(db)

    test_messages = [
        "1",
        "Ahmet Yılmaz",
        "ABC Makina",
        "Bosch XR100 - 5 Adet",
        "İstanbul Kadıköy",
        "05551112233",
        "evet"
    ]

    from_ = "test_user"

    state = state_manager.load(from_)

    outputs = []

    for msg in test_messages:

        state["user_message"] = msg
        state["whatsapp_number"] = from_

        result = agent_service.process(state)

        state_manager.save(from_, result)

        outputs.append({
            "input": msg,
            "output": result.get("bot_response"),
            "step": result.get("current_step")
        })

        state = result

    return {
        "status": "TEST_COMPLETED",
        "trace_user": from_,
        "flow": outputs
    }