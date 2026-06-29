from langgraph.graph import StateGraph, END

from app.state.chat_state import ChatState

from app.agents.nodes.greeting_node import greeting_node
from app.agents.nodes.order_node import order_node
from app.agents.nodes.save_order_node import save_order_node
from app.agents.nodes.rag_node import rag_node
from app.agents.nodes.handover_node import handover_node


# ----------------------------
# GRAPH BUILDER
# ----------------------------

builder = StateGraph(ChatState)

# ----------------------------
# NODES
# ----------------------------

builder.add_node("greeting", greeting_node)
builder.add_node("order", order_node)
builder.add_node("save_order", save_order_node)
builder.add_node("rag", rag_node)
builder.add_node("handover", handover_node)

# ----------------------------
# ENTRY ROUTING (INTENT BASED)
# ----------------------------

builder.add_conditional_edges(
    "__start__",
    lambda state: state.get("current_intent") or "greeting",
    {
        "greeting": "greeting",
        "order": "order",
        "rag": "rag",
        "handover": "handover"
    }
)

# ----------------------------
# ORDER FLOW CHAIN
# ----------------------------

builder.add_edge("order", "save_order")

# ----------------------------
# END STATES
# ----------------------------

builder.add_edge("save_order", END)
builder.add_edge("greeting", END)
builder.add_edge("rag", END)
builder.add_edge("handover", END)

# ----------------------------
# COMPILE GRAPH
# ----------------------------

graph = builder.compile()