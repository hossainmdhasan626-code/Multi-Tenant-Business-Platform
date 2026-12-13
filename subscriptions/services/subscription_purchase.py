import uuid

# ---Django---
from django.db import transaction
from rest_framework.exceptions import NotFound

# ---Services---
from payment_transactions.models import PaymentTransaction

# ---Serializer---
from payment_transactions.serializer import PaymentTransactionSerializer

# ---Model---
from subscriptions.models import SubscriptionPlan


@transaction.atomic
def subscription_purchase(tenant, pk):
    # সিলেক্ট করা সাবস্ক্রিপশন বের করে আনা।
    try:
        subscription = SubscriptionPlan.objects.get(id=pk, is_active=True)
    except SubscriptionPlan.DoesNotExist:
        raise NotFound("আপনার চাওয়া সাবস্ক্রিপশন প্যাকেজটি খুঁজে পাওয়া যায়নি।")

    unique_id = uuid.uuid4().hex[:12].upper()
    transaction_id = f"TXN_{unique_id}"

    # Create a Payment Transaction
    payment_transaction = PaymentTransaction.objects.create(
        tenant=tenant,
        amount=subscription.price,
        payment_provider=PaymentTransaction.Provider.FAKE,
        transaction_id=transaction_id,
        subscrip=subscription,
        payment_purpose=PaymentTransaction.Purpose.SUBSCRIPTION,
    )

    serializer = PaymentTransactionSerializer(instance=payment_transaction)

    return serializer.data
