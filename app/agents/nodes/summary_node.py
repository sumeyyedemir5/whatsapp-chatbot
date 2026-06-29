from app.services.llm_service import generate_summary


def summary_node(state):

    summary = generate_summary(state)

    return {
        **state,
        "conversation_summary": summary,
        "bot_response": "Konuşma özeti hazırlandı. Temsilciye aktarılıyor..."
    }