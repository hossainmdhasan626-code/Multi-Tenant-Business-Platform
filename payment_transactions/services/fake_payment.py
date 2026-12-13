# ---Django---
from django.db import transaction

# ---Drf---
from rest_framework.exceptions import NotFound

# ---Services---
from common.services.parse_int import parse_int
from credits_system.services.add_purchased_credits_to_tenant import (
    add_purchased_credits_to_tenant,
)

# ---Model---
from payment_transactions.models import PaymentTransaction
from subscriptions.services.add_purchased_subscriptions_to_tenant import (
    add_purchased_subscriptions_to_tenant,
)


@transaction.atomic
def fake_payment(request, result, payment_id, salesman):

    payment_id = parse_int(data=payment_id, field="payment_id")

    try:
        payment_transaction = PaymentTransaction.objects.select_for_update().get(
            tenant=request.user.tenant, id=payment_id
        )
    except PaymentTransaction.DoesNotExist:
        raise NotFound("আপনার চাওয়া পেমেন্টটি খুঁজে পাওয়া যায়নি।")

    if payment_transaction.payment_purpose == PaymentTransaction.Purpose.CREDIT_TOPUP:
        return add_purchased_credits_to_tenant(
            tenant=request.user.tenant,
            payment_id=payment_id,
            result=result,
            salesman=salesman,
        )
    elif payment_transaction.payment_purpose == PaymentTransaction.Purpose.SUBSCRIPTION:
        return add_purchased_subscriptions_to_tenant(
            tenant=request.user.tenant, payment_id=payment_id, result=result
        )
