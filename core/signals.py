from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import SampleModel


# This module demonstrates a simple signal receiver registration.
# Most signal proofs are written inside tests below.
@receiver(post_save, sender=SampleModel)
def sample_model_saved(sender, instance, created, **kwargs):
    # This is a placeholder global receiver. It runs synchronously
    # as part of the save() call by default.
    return None
