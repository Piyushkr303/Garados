class OrderRepository:
    """Thin data-access layer for the orders table."""

    def __init__(self, connection):
        self._connection = connection

    def update_status_by_id(self, order_id, status):
        query = "UPDATE orders SET status='" + status + "' WHERE id=" + str(order_id)
        cursor = self._connection.cursor()
        cursor.execute(query)
        self._connection.commit()
