from app.state.chat_state import ChatState


def rag_node(state: ChatState):

    state["bot_response"] = (
        "Ürün ve şirket bilgi sistemi henüz yapılandırılmadı."
    )

    return state