# ---Django---
from django.db import models

# ---Custom reuable field---
from common.models import TimeStampedModel


class PaymentTransaction(TimeStampedModel):
    class Provider(models.TextChoices):
        BKASH = "BKASH", "bKash"
        NAGAD = "NAGAD", "Nagad"
        SSLCOMMERZ = "SSLCOMMERZ", "SSLCommerz"
        STRIPE = (
            "STRIPE",
            "Stripe",
        )
        FAKE = "FAKE", "Fake (testing)"

    class Status(models.TextChoices):
        INITIATED = "INITIATED", "Initiated"
        PENDING = "PENDING", "Pending"
        SUCCESS = "SUCCESS", "Success"
        FAILED = "FAILED", "Failed"

    class Purpose(models.TextChoices):
        SUBSCRIPTION = "SUBSCRIPTION", "Subscription Plan Purchase"
        CREDIT_TOPUP = "CREDIT_TOPUP", "Credit Top-up Purchase"

    tenant = models.ForeignKey(
        "tenants.Tenant", on_delete=models.CASCADE, related_name="payment_transactions"
    )
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_provider = models.CharField(max_length=20, choices=Provider.choices)
    transaction_id = models.CharField(
        max_length=255, unique=True, null=True, blank=True
    )
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.INITIATED
    )
    credit = models.IntegerField(default=0)
    subscrip = models.ForeignKey(
        "subscriptions.SubscriptionPlan",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="subscription_plan",
    )

    credit_package = models.ForeignKey(
        "subscriptions.CreditPackage",
        null=True,
        blank=True,
        on_delete=models.PROTECT,
        related_name="credit_package",
    )
    payment_purpose = models.CharField(max_length=30, choices=Purpose.choices)
