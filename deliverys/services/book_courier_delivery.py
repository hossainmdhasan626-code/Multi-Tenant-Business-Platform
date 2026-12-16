import uuid

# ----Django---
from django.db import transaction
from django.utils import timezone

# ---Drf---
from rest_framework import status
from rest_framework.exceptions import APIException, NotFound, ValidationError

# ---Servics---
from common.services.parse_int import parse_int

# ---Model---
from deliverys.models import CourierDelivery

# ---Serializer---
from deliverys.serializers import CourierDeliverySerializer
from invoices.models import Invoice


class ConflictError(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "এই ইনভয়েসের জন্য ইতিমধ্যে কুরিয়ার বুকিং করা হয়েছে।"
    default_code = "conflict"


@transaction.atomic
def book_courier_delivery(invoice_id, tenant, result, courier_name="Steadfast"):

    invoice_id = parse_int(data=invoice_id, field="invoice_id")

    # ইনভয়েস বের করে আনা।
    try:
        invoice = Invoice.objects.select_related("courier_delivery").get(
            tenant=tenant, id=invoice_id
        )
    except Invoice.DoesNotExist:
        raise NotFound("নির্দিষ্ট ইনভয়েসটি পাওয়া যায়নি।")

    if hasattr(invoice, "courier_delivery"):
        raise ConflictError()

    # রেন্ডম একটি ট্র্যাকিং আইডি
    unique_tracking_code = f"COURIER-TRACKING-CODE-{uuid.uuid4().hex[:12].upper()}"

    fake_api_response = {
        "status": result,
        "message": "Consignment created successfully",
        "tracking_code": unique_tracking_code,
        "consignment": {
            "recipient_name": invoice.customer.name
            if invoice.customer and invoice.customer.name
            else "Test Customer",
            "recipient_phone": invoice.customer.phone
            if invoice.customer and invoice.customer.phone
            else "01700000000",
            "recipient_address": invoice.customer.address
            if invoice.customer and invoice.customer.address
            else "Dhaka, Bangladesh",
            "invoice": invoice.id,
            "amount_to_collect": float(invoice.total),
        },
    }

    if result == "success":
        courier_delivery = CourierDelivery.objects.create(
            tenant=tenant,
            sale=invoice,
            courier_name=courier_name,
            tracking_id=unique_tracking_code,
            delivery_status=CourierDelivery.DeliveryStatus.BOOKED,
            booking_response=fake_api_response,  # জেসন ফিল্ডে পুরো রেসপন্স সেভ হলো
            shipped_at=timezone.now(),
        )

        serializer = CourierDeliverySerializer(instance=courier_delivery)
        return serializer.data
