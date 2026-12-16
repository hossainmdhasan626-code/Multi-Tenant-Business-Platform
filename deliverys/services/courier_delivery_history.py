# ---Servics---
from common.services.get_history_with_reusable_custom_pagination import (
    get_history_with_reusable_custom_pagination,
)

# ---Model---
from deliverys.models import CourierDelivery

# ---Serializer---
from deliverys.serializers import CourierDeliverySerializer


def courier_delivery_history(request, view_instance):

    return get_history_with_reusable_custom_pagination(
        model_instance=CourierDelivery,
        request=request,
        serializer=CourierDeliverySerializer,
        view_instance=view_instance,
        page_size=10,
    )
