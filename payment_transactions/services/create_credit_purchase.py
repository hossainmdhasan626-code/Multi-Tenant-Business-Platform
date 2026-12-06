import uuid

# ---Django---
from django.db import transaction

# ---Drf---
from rest_framework.exceptions import NotFound

# ---Services---
from common.services.parse_int import parse_int

# ---Model---
from payment_transactions.models import PaymentTransaction

# ---Serializer---
from payment_transactions.serializer import PaymentTransactionSerializer

# ---Model---
from subscriptions.models import CreditPackage


@transaction.atomic
def create_credit_purchase(tenant, credit_amount):

    # credit valu is it legal
    credit_amount = parse_int(data=credit_amount, field="Credit")

    try:
        credit_package = CreditPackage.objects.get(
            credits=credit_amount, is_active=True
        )
    except CreditPackage.DoesNotExist:
        raise NotFound("আপনার চাওয়া প্যাকেজটি খুঁজে পাওয়া যায়নি।")

    unique_id = uuid.uuid4().hex[:12].upper()
    transaction_id = f"TXN_{unique_id}"

    # Create a Payment Transaction
    payment_transaction = PaymentTransaction.objects.create(
        tenant=tenant,
        amount=credit_package.price,
        credit=credit_package.credits,
        payment_provider=PaymentTransaction.Provider.FAKE,
        transaction_id=transaction_id,
        credit_package=credit_package,
        payment_purpose=PaymentTransaction.Purpose.CREDIT_TOPUP,
    )

    serializer = PaymentTransactionSerializer(instance=payment_transaction)

    return serializer.data
