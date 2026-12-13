# ---Django---
from django.utils import timezone

# ---Model---
from subscriptions.models import TenantSubscription


def is_tenant_unlimited(tenant):

    try:
        subscription = TenantSubscription.objects.get(tenant=tenant)
    except TenantSubscription.DoesNotExist:
        return False

    if subscription.status != TenantSubscription.Status.ACTIVE:
        return False

    if subscription.plan.is_unlimited_credits != True:
        return False

    present_date = timezone.now()

    return subscription.end_date > present_date
