# ---Django---
from django.urls import path

# ---APIView---
from payment_transactions.views import (
    FakePaymentConfirmAPIView,
    PaymentHistoryAPIView,
    # PaymentTransactionAPIView,
)

urlpatterns = [
    # path(
    #     "credit-purchase/", PaymentTransactionAPIView.as_view(), name="credit-purchase"
    # ),
    path(
        "fake-payment/<int:pk>/",
        FakePaymentConfirmAPIView.as_view(),
        name="fake-payment",
    ),
    path("payments/", PaymentHistoryAPIView.as_view(), name="payment-history"),
]
