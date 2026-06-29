from app.agents.nodes.order_node import (
    order_node
)

state = {
    "current_step": None
}

messages = [
    "",
    "Ahmet Yılmaz",
    "ABC Makina",
    "Bosch XR100 - 5 Adet",
    "İstanbul",
    "05551112233"
]

for msg in messages:

    state["user_message"] = msg

    state = order_node(state)

    print("=" * 50)

    print(state["bot_response"])