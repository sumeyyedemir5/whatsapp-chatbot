from app.services.order_service import OrderService

order_service = OrderService()


def order_tool(state: dict):

    return {
        "tool": "order",
        "result": order_service.normalize_order(state)
    }
