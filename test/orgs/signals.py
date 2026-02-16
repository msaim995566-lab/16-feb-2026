from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Patient , Claim 
from django.shortcuts import get_object_or_404 

@receiver(post_save,sender=User)
def create_patient(sender,instance,created,**kwargs):
    if created:
        Patient.objects.create(
            user=instance
        )

@receiver(post_save,sender=Claim)
def update_status(sender,instance,**kwargs):
    if instance.paymnet == "self":
        instance.status = "paid"
    elif instance.paymnet == "insurance":
        instance.status = "not_paid"
    instance.total = instance.procedure.price