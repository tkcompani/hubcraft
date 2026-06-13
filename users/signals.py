from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings

from .models import DesignerProfile, ClientProfile

User = settings.AUTH_USER_MODEL

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):

    if created:

        if instance.account_type == "DESIGNER":
            DesignerProfile.objects.create(user=instance)

        elif instance.account_type == "CLIENT":
            ClientProfile.objects.create(user=instance)

