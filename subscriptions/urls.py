# ---Django---
from django.urls import path

# ---APIView---
from subscriptions.views import (
    SubscriptionPlanAPIView,
    TenantSubscriptionPurchaseAPIView,
)

urlpatterns = [
    path("", SubscriptionPlanAPIView.as_view(), name="subscription_plan"),
    path(
        "subscription-purchase/<int:pk>/",
        TenantSubscriptionPurchaseAPIView.as_view(),
        name="subscription-purchase",
    ),
]
