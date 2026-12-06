# ---Django---
from django.db import transaction

# ---Drf---
from rest_framework import status
from rest_framework.exceptions import APIException, NotFound, ValidationError

# ---Services---
from common.services.parse_int import parse_int
from credits_system.models import CreditTransaction, TenantCreditBalance

# ---Model---
from payment_transactions.models import PaymentTransaction

# ---Serializer---
from payment_transactions.serializer import PaymentTransactionSerializer


class ConflictError(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "পেমেন্টটি আগেই প্রসেস করা হয়েছে।"
    default_code = "conflict"


@transaction.atomic
def confirm_fake_payment(tenant, payment_id, result, salesman):

    if not isinstance(result, str) or not result in ("success", "failure"):
        raise ValidationError('রেজাল্ট অবশ্যই "success" অথবা "failure" হতে হবে।')

    payment_id = parse_int(data=payment_id, field="payment_id")

    try:
        payment_transaction = PaymentTransaction.objects.select_for_update().get(
            tenant=tenant, id=payment_id
        )
    except PaymentTransaction.DoesNotExist:
        raise NotFound("আপনার চাওয়া পেমেন্টটি খুঁজে পাওয়া যায়নি।")

    if (
        not payment_transaction.payment_purpose
        == PaymentTransaction.Purpose.CREDIT_TOPUP
    ):
        raise ValidationError("এই পেমেন্টটি ক্রেডিট কেনার জন্য নয়।")

    if not payment_transaction.status == PaymentTransaction.Status.INITIATED:
        raise ConflictError()

    if result == "success":
        payment_transaction.status = PaymentTransaction.Status.SUCCESS
        payment_transaction.save(update_fields=["status"])

        try:
            tenant_credit_balance = TenantCreditBalance.objects.select_for_update().get(
                tenant=tenant
            )
        except TenantCreditBalance.DoesNotExist:
            raise NotFound("আপনার ক্রেডিট ব্যালেন্স খুঁজে পাওয়া যায়নি।")

        tenant_credit_balance.purchased_credits += payment_transaction.credit
        tenant_credit_balance.save(update_fields=["purchased_credits"])

        total_credit = (
            tenant_credit_balance.free_credits + tenant_credit_balance.purchased_credits
        )

        CreditTransaction.objects.create(
            tenant=tenant,
            amount=payment_transaction.credit,
            transaction_type=CreditTransaction.TransactionType.PURCHASE,
            credit_bucket="PURCHASED",
            balance_after=total_credit,
            reference=payment_id,
            created_by=salesman,
        )

        serializer = PaymentTransactionSerializer(instance=payment_transaction)
        return serializer.data

    if result == "failure":
        payment_transaction.status = PaymentTransaction.Status.FAILED
        payment_transaction.save(update_fields=["status"])

        serializer = PaymentTransactionSerializer(instance=payment_transaction)
        return serializer.data
