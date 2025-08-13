from django.db.models.signals import pre_save
from django.db.models.signals import post_delete
from django.dispatch import receiver
from .models import Annonce  

@receiver(post_delete, sender=Annonce)
def supprimer_image_associe(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)


@receiver(pre_save, sender=Annonce)
def supprimer_ancien_image_en_changement(sender, instance, **kwargs):
    if not instance.pk:
        return

    try:
        ancien_image = Annonce.objects.get(pk=instance.pk).image
    except Annonce.DoesNotExist:
        return

    nouveau_image = instance.image
    if ancien_image and ancien_image != nouveau_image:
        ancien_image.delete(save=False)
