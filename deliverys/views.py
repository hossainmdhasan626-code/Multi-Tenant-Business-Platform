# ---Drf---
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from common.permissions.IsOwnerOrManager import IsOwnerOrManager

# ---Custom permission---
from common.permissions.IsTenantUser import IsTenantUser

# ---Services---
from deliverys.services.book_courier_delivery import book_courier_delivery
from deliverys.services.courier_delivery_history import courier_delivery_history

# Create your views here.


class CourierDeliveryBookingHistoryAPIView(APIView):
    permission_classes = [IsAuthenticated, IsTenantUser, IsOwnerOrManager]

    def get(self, request):

        data = courier_delivery_history(request=request, view_instance=self)

        return Response(
            {
                "message": "বুকিংকৃত সকল ডেলিভারির তালিকা সফলভাবে পাওয়া গেছে।",
                "data": data,
            },
            status=status.HTTP_200_OK,
        )


class CourierDeliveryBookingAPIView(APIView):
    permission_classes = [IsAuthenticated, IsTenantUser, IsOwnerOrManager]

    def post(self, request, pk):

        if isinstance(request.data, dict):
            result = request.data.get("result")

            if not isinstance(result, str) or not result in ("success", "failure"):
                raise ValidationError('রেজাল্ট অবশ্যই "success" অথবা "failure" হতে হবে।')

            if result == "failure":
                return Response(
                    {
                        "message": "দুঃখিত, কুরিয়ার বুকিং সফল হয়নি। অনুগ্রহ করে কিছুক্ষণ পর আবার চেষ্টা করুন।",
                    },
                    status=status.HTTP_502_BAD_GATEWAY,
                )
        else:
            raise ValidationError("ডাটা অবশ্যই একটি অবজেক্ট আকারে পাঠান।")

        book_courier = book_courier_delivery(
            invoice_id=pk, tenant=request.user.tenant, result=result
        )

        if result == "success":
            return Response(
                {"message": "কুরিয়ার বুকিং সফলভাবে সম্পন্ন হয়েছে", "data": book_courier},
                status=status.HTTP_201_CREATED,
            )
