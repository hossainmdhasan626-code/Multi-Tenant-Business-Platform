# ---Drf---
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

# ---Custom permission---
from common.permissions.IsOwner import IsOwner
from common.permissions.IsTenantUser import IsTenantUser

# ---Services---
from credits_system.services.all_credit import all_credit
from credits_system.services.credit_purchase import credit_purchase
from credits_system.services.CreditTransactionServices import CreditTransactionServices


# Create your views here.
class TenantCreditBalanceAPIView(APIView):
    permission_classes = [IsAuthenticated, IsTenantUser, IsOwner]

    def get(self, request):
        credit_all = all_credit(tenant=request.user.tenant)

        return Response(
            {"message": "টিন্যান্টের ক্রেডিট সফলভাবে পাওয়া গেছে।", "data": credit_all},
            status=status.HTTP_200_OK,
        )


class CreditPurchaseAPIView(APIView):
    permission_classes = [IsAuthenticated, IsTenantUser, IsOwner]

    def post(self, request):

        if not isinstance(request.data, dict):
            raise ValidationError("ডাটা অবশ্যই একটি অবজেক্ট আকারে পাঠান।")

        credits_amount = request.data.get("credits")

        data = credit_purchase(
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


class CreditTransactionAPIView(APIView):
    permission_classes = [IsAuthenticated, IsTenantUser, IsOwner]

    def get(self, request):

        credit_transaction = CreditTransactionServices().CreditTransaction(
            tenant=request.user.tenant
        )

        return Response(
            {
                "message": "ক্রেডিট এর ট্রানসাকশান টি সফল ভাবে পাওয়া গেছে।",
                "data": credit_transaction,
            },
            status=status.HTTP_200_OK,
        )


class CreditTransactionDetailsAPIView(APIView):
    permission_classes = [IsAuthenticated, IsTenantUser, IsOwner]

    def get(self, request, pk):

        credit_details = CreditTransactionServices().CreditTransactionDetails(
            tenant=request.user.tenant, id=pk
        )

        return Response(
            {
                "message": "নির্দিষ্ট ক্রেডিট এর ট্রানসাকশান টি সফল ভাবে পাওয়া গেছে।",
                "data": credit_details,
            },
            status=status.HTTP_200_OK,
        )
