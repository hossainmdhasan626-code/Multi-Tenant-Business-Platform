# ---Services---
from common.services.reusable_custom_pagination import reusable_custom_pagination

# ---Model---
from payment_transactions.models import PaymentTransaction

# ---Serializer---
from payment_transactions.serializer import PaymentTransactionSerializer


def payment_history(request, view_instance):

    payment_transaction = PaymentTransaction.objects.filter(
        tenant=request.user.tenant
    ).order_by("-created_date")

    return reusable_custom_pagination(
        queryset=payment_transaction,
        request=request,
        serializer_class=PaymentTransactionSerializer,
        view_instance=view_instance,
        page_size=10,
    )
