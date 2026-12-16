# ---Services---
from common.services.get_history_with_reusable_custom_pagination import (
    get_history_with_reusable_custom_pagination,
)

# ---Model---
from payment_transactions.models import PaymentTransaction

# ---Serializer---
from payment_transactions.serializer import PaymentTransactionSerializer


def payment_history(request, view_instance):

    # payment_transaction = PaymentTransaction.objects.filter(
    #     tenant=request.user.tenant
    # ).order_by("-created_date")

    # if not payment_transaction.exists():
    #     raise NotFound()

    # return reusable_custom_pagination(
    #     queryset=payment_transaction,
    #     request=request,
    #     serializer_class=PaymentTransactionSerializer,
    #     view_instance=view_instance,
    #     page_size=10,
    # )

    return get_history_with_reusable_custom_pagination(
        model_instance=PaymentTransaction,
        request=request,
        serializer=PaymentTransactionSerializer,
        view_instance=view_instance,
        page_size=10,
    )
