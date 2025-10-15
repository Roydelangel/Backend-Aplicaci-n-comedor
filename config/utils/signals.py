from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.conf import settings
from core.models import Tenant

@receiver(post_save, sender=Tenant)
@receiver(post_delete, sender=Tenant)
def update_allowed_hosts(sender, instance, **kwargs):
    tenant_domains = list(Tenant.objects.values_list('domain', flat=True))
    settings.ALLOWED_HOSTS = tenant_domains + ["localhost", "127.0.0.1"]
