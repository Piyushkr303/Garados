import pytest

from authorization_service import AuthorizationService
from order_service import OrderNotFoundError, OrderService


def build_service():
    auth = AuthorizationService()
    auth.grant_access("user-1", "order-1")
    orders = {
        "order-1": {"id": "order-1", "status": "placed"},
    }
    return OrderService(authorization_service=auth, orders=orders), auth


def test_refund_order_marks_order_as_refunded():
    service, _ = build_service()

    result = service.refund_order("user-1", "order-1")

    assert result["status"] == "refunded"
    assert service.get_order_status("order-1") == "refunded"


def test_refund_order_denies_unauthorized_user():
    service, _ = build_service()

    with pytest.raises(PermissionError):
        service.refund_order("user-2", "order-1")


def test_get_order_status_raises_for_unknown_order():
    service, _ = build_service()

    with pytest.raises(OrderNotFoundError):
        service.get_order_status("does-not-exist")


def test_cancel_order_marks_order_as_cancelled():
    service, _ = build_service()

    result = service.cancel_order("user-1", "order-1", reason="customer request")

    assert result["status"] == "cancelled"
    assert service.get_order_status("order-1") == "cancelled"
