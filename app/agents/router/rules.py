"""
Fast rule-based intent detection.

This layer runs BEFORE LLM to reduce cost and latency.
"""

def rule_based_intent(message: str) -> str | None:

    msg = message.lower()

    # Greeting patterns
    if any(x in msg for x in ["merhaba", "selam", "hello", "hi"]):
        return "greeting"

    # Order patterns
    if any(x in msg for x in ["sipariş", "order", "fiyat", "ürün", "satın"]):
        return "order"

    # Human handover
    if any(x in msg for x in ["temsilci", "insan", "yetkili"]):
        return "handover"

    return None
