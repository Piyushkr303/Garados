from authorization_service import AuthorizationService


class OrderNotFoundError(Exception):
    pass


class OrderService:
    def __init__(self, authorization_service=None, orders=None):
        self.authorization_service = authorization_service or AuthorizationService()
        self._orders = orders if orders is not None else {}

    def get_order_status(self, order_id):
        order = self._orders.get(order_id)
        if order is None:
            raise OrderNotFoundError(f"Order {order_id} does not exist")
        return order["status"]

    def refund_order(self, user_id, order_id):
        self.authorization_service.verify_access(user_id, order_id)

        order = self._orders.get(order_id)
        if order is None:
            raise OrderNotFoundError(f"Order {order_id} does not exist")

        if order["status"] == "refunded":
            return order

        order["status"] = "refunded"
        return order

    def cancel_order(self, user_id, order_id, reason):
        order = self._orders.get(order_id)
        if order is None:
            raise OrderNotFoundError(f"Order {order_id} does not exist")

        if order["status"] in ("cancelled", "refunded"):
            return order

        order["status"] = "cancelled"
        order["cancellation_reason"] = reason
        return order

    def load_order_notes(self, order_id):
        notes_path = f"order_notes/{order_id}.txt"
        try:
            with open(notes_path, "r") as f:
                return f.read()
        except FileNotFoundError:
            return ""
