# ---DRF---
from rest_framework import serializers

# ---Model---
from payment_transactions.models import PaymentTransaction


class PaymentTransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentTransaction
        fields = [
            "id",
            "amount",
            "payment_provider",
            "credit",
            "status",
            "payment_purpose",
        ]
        read_only_fields = [
            "id",
            "tenant",
            "amount",
            "payment_provider",
            "transaction_id",
            "status",
            "credit",
            "subscrip",
            "payment_purpose",
        ]
