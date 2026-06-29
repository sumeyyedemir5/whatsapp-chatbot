from app.agents.router.rules import rule_based_intent
from app.agents.router.llm_router import llm_route_intent


def route_intent(state: dict) -> str:

    message = state.get("user_message", "")

    # ---------------------------
    # 1. FAST RULE CHECK
    # ---------------------------
    rule_intent = rule_based_intent(message)

    if rule_intent:
        return rule_intent

    # ---------------------------
    # 2. LLM FALLBACK
    # ---------------------------
    llm_intent = llm_route_intent(message)

    return llm_intent
