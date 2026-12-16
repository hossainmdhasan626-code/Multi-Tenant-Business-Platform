# ---Django---
from django.urls import path

# ---APIView---
from deliverys.views import (
    CourierDeliveryBookingAPIView,
    CourierDeliveryBookingHistoryAPIView,
)

urlpatterns = [
    path(
        "",
        CourierDeliveryBookingHistoryAPIView.as_view(),
        name="courier-delivery-history",
    ),
    path("<int:pk>/", CourierDeliveryBookingAPIView.as_view(), name="courier-delivery"),
]
