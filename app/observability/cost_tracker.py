class CostTracker:

    def __init__(self):

        self.total_cost = 0.0


    def add_cost(self, model: str, tokens: int):

        # simplified cost model
        cost_per_1k = {
            "gpt-4o-mini": 0.0005
        }

        cost = (tokens / 1000) * cost_per_1k.get(model, 0)

        self.total_cost += cost

        return cost
