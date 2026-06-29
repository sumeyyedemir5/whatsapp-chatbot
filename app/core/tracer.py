from app.observability.event_store import EventStore
from app.observability.cost_tracker import CostTracker
from app.observability.tracer import Tracer

# Global singleton instance
tracer = Tracer()

class Tracer:

    def __init__(self):

        self.store = EventStore()
        self.cost = CostTracker()


    def trace(self, session_id: str, event_type: str, data: dict):

        return self.store.log(session_id, event_type, data)


    def track_llm_cost(self, model: str, tokens: int):

        return self.cost.add_cost(model, tokens)