from app.rag.rag_service import RAGService

rag_service = RAGService()


def rag_tool(state: dict):

    question = state.get("user_message", "")

    answer = rag_service.answer(question)

    return {
        "tool": "rag",
        "result": answer
    }
