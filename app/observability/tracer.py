from app.observability.event_store import EventStore
from app.observability.cost_tracker import CostTracker


class Tracer:
    """
    Core observability engine:
    - event logging
    - cost tracking
    """

    def __init__(self):

        self.store = EventStore()
        self.cost = CostTracker()

    # ----------------------------
    # EVENT TRACE
    # ----------------------------
    def trace(self, session_id: str, event_type: str, data: dict):

        return self.store.log(
            session_id=session_id,
            event_type=event_type,
            data=data
        )

    # ----------------------------
    # LLM COST TRACKING
    # ----------------------------
    def track_llm_cost(self, model: str, tokens: int):

        return self.cost.add_cost(
            model=model,
            tokens=tokens
        )