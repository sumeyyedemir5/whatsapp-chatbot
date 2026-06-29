from app.services.handover_service import send_to_agent


def handover_node(state):

    state["handover_requested"] = True
    state["handover_status"] = "pending"

    # CRM pipeline
    send_to_agent(state)

    return {
        **state,
        "handover_status": "done",
        "bot_response": (
            "👨‍💼 Müşteri temsilcisine aktarıldınız.\n"
            "En kısa sürede dönüş yapılacaktır."
        )
    }