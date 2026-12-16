# ---Drf---
from rest_framework.exceptions import NotFound

# ---Services---
from common.services.reusable_custom_pagination import reusable_custom_pagination


def get_history_with_reusable_custom_pagination(
    model_instance, request, serializer, view_instance, page_size
):

    queryset = model_instance.objects.filter(tenant=request.user.tenant).order_by(
        "-created_date"
    )

    return reusable_custom_pagination(
        queryset=queryset,
        request=request,
        serializer_class=serializer,
        view_instance=view_instance,
        page_size=page_size,
    )
