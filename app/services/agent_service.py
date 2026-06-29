from app.database.session import SessionLocal
from app.core.dependencies import get_order_service
from app.agents.graph import graph

class AgentService:

    def __init__(self):
        from app.agents.graph import graph
        self.graph = graph

    def process(self, state: dict):

        db = SessionLocal()

        try:
            order_service = get_order_service(db)

            config = {
                "configurable": {
                    "db": db,
                    "order_service": order_service
                }
            }

            result = self.graph.invoke(state, config=config)

            return result

        finally:
            db.close()