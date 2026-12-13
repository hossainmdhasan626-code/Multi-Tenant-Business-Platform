# ---Django---
from django.urls import path

# ---APIView---
from credits_system.views import (
    CreditPurchaseAPIView,
    CreditTransactionAPIView,
    CreditTransactionDetailsAPIView,
    TenantCreditBalanceAPIView,
)

urlpatterns = [
    path("", TenantCreditBalanceAPIView.as_view(), name="tenant-credit-balance"),
    path(
        "credit-transaction/",
        CreditTransactionAPIView.as_view(),
        name="credit-transaction",
    ),
    path("credit-purchase/", CreditPurchaseAPIView.as_view(), name="credit-purchase"),
    path(
        "<int:pk>/credit-transaction-details/",
        CreditTransactionDetailsAPIView.as_view(),
        name="credit-transaction-details",
    ),
]
