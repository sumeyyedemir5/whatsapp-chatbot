from openai import OpenAI

from app.agents.tools.order_tool import order_tool
from app.agents.tools.rag_tool import rag_tool
from app.agents.tools.handover_tool import handover_tool

client = OpenAI()


SYSTEM_PROMPT = """
You are a tool selection AI.

Choose ONE tool only:

- order_tool
- rag_tool
- handover_tool

Return only tool name.
"""


TOOL_MAP = {
    "order_tool": order_tool,
    "rag_tool": rag_tool,
    "handover_tool": handover_tool
}


def run_agent(state: dict):

    message = state.get("user_message", "")

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": message}
        ],
        temperature=0
    )

    tool_name = response.choices[0].message.content.strip()

    tool_func = TOOL_MAP.get(tool_name)

    if not tool_func:
        return {
            **state,
            "bot_response": "Sistem hatası: tool bulunamadı."
        }

    result = tool_func(state)

    return {
        **state,
        "tool_used": tool_name,
        "tool_result": result,
        "bot_response": result.get("result")
    }
