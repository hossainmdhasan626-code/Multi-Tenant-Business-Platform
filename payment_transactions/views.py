# ---Drf---
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

# ---Custom Permission---
from common.permissions.IsOwner import IsOwner
from payment_transactions.services.confirm_fake_payment import confirm_fake_payment

# ---Services---
from payment_transactions.services.create_credit_purchase import create_credit_purchase
from payment_transactions.services.payment_history import payment_history


# Create your views here.
class PaymentTransactionAPIView(APIView):
    permission_classes = [IsAuthenticated, IsOwner]

    def post(self, request):

        if not isinstance(request.data, dict):
            raise ValidationError("ডাটা অবশ্যই একটি অবজেক্ট আকারে পাঠান।")

        credits_amount = request.data.get("credits")

        data = create_credit_purchase(
            tenant=request.user.tenant,
            credit_amount=credits_amount,
        )

        return Response(
            {
                "message": "ক্রেডিট কেনার অনুরোধ সফলভাবে তৈরি হয়েছে।",
                "data": data,
            },
            status=status.HTTP_201_CREATED,
        )


class FakePaymentConfirmAPIView(APIView):
    permission_classes = [IsAuthenticated, IsOwner]

    def post(self, request, pk):

        if isinstance(request.data, dict):
            result = request.data.get("result")
        else:
            raise ValidationError("ডাটা অবশ্যই একটি অবজেক্ট আকারে পাঠান।")

        salesman = request.user

        data = confirm_fake_payment(
            tenant=request.user.tenant, payment_id=pk, result=result, salesman=salesman
        )

        if result == "success":
            return Response(
                {"message": "পেমেন্ট সফল হয়েছে এবং ক্রেডিট যোগ করা হয়েছে।", "data": data},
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
