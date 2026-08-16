class PaymentClient:
    def __init__(self, api_key):
        self.api_key = api_key

    def charge(self, order_id, amount_cents):
        # Placeholder for the real payment provider call.
        return {"order_id": order_id, "amount_cents": amount_cents, "status": "charged"}


def get_payment_client():
    api_key = "REPLACE_WITH_REAL_KEY_some_fake_value_here"
    return PaymentClient(api_key=api_key)
