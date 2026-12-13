# ---Drf---
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

# ---Custom Permission---
from common.permissions.IsOwner import IsOwner

# ---Services---
from payment_transactions.services.fake_payment import fake_payment
from payment_transactions.services.payment_history import payment_history


# Create your views here.
class FakePaymentConfirmAPIView(APIView):
    permission_classes = [IsAuthenticated, IsOwner]

    def post(self, request, pk):

        if isinstance(request.data, dict):
            result = request.data.get("result")
        else:
            raise ValidationError("ডাটা অবশ্যই একটি অবজেক্ট আকারে পাঠান।")

        salesman = request.user

        data = fake_payment(
            request=request, payment_id=pk, result=result, salesman=salesman
        )

        if result == "success":
            return Response(
                {"message": "ক্রেডিট যোগ করা হয়েছে", "data": data},
                status=status.HTTP_200_OK,
            )
        if result == "failure":
            return Response(
                {
                    "message": "পেমেন্ট ব্যর্থ হয়েছে। কোনো ক্রেডিট যোগ করা হয়নি।",
                    "data": data,
                },
                status=status.HTTP_200_OK,
            )


class PaymentHistoryAPIView(APIView):
    permission_classes = [IsAuthenticated, IsOwner]

    def get(self, request):

        data = payment_history(request=request, view_instance=self)

        return Response(
            {"message": "পেমেন্টের তালিকা সফলভাবে পাওয়া গিয়েছে।", "data": data},
            status=status.HTTP_200_OK,
        )
