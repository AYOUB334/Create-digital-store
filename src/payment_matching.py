"""Experimental provider-independent payment matching; no live API integration."""
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

@dataclass(frozen=True)
class Order:
    amount: Decimal
    currency: str
    created_at: datetime
    payer_id: str
    receiver_id: str

@dataclass(frozen=True)
class Payment:
    transaction_id: str
    amount: Decimal
    currency: str
    received_at: datetime
    payer_id: str
    receiver_id: str
    confirmed: bool

def matches(order: Order, payment: Payment, used_ids: set[str]) -> bool:
    """Call only with authenticated provider records. Persist uniqueness atomically."""
    if not order.created_at.utcoffset() is not None or payment.received_at.utcoffset() is None:
        return False
    return (payment.confirmed and bool(payment.transaction_id)
            and payment.transaction_id not in used_ids
            and order.amount.is_finite() and payment.amount.is_finite()
            and order.amount > 0 and order.amount == payment.amount
            and bool(order.currency) and order.currency == payment.currency
            and bool(order.payer_id) and order.payer_id == payment.payer_id
            and bool(order.receiver_id) and order.receiver_id == payment.receiver_id
            and order.created_at <= payment.received_at <= order.created_at + timedelta(minutes=30))
