from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Organization(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Practice(models.Model):
    organization = models.ForeignKey(Organization,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=1000)
    phone_number = models.CharField(max_length=13)
    email = models.EmailField()

    def __str__(self):
        return self.name
    
class Procedure(models.Model):
    practice = models.ManyToManyField(Practice,related_name="procedures")
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.name

class Patient(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Claim(models.Model):
    PAYMENT_CHOICE = [
        ('insurance','insurance'),
        ('self',"self")
    ]
    STATUS_CHOICE = [
        ("paid","paid"),
        ("not_paid","not_paid")
    ]
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    practics = models.ForeignKey(Practice,on_delete=models.CASCADE)
    procedure = models.ForeignKey(Procedure,on_delete=models.CASCADE)
    total = models.PositiveIntegerField(null=True,blank=True)
    paymnet = models.CharField(max_length=100,choices=PAYMENT_CHOICE,default='insurance')
    status = models.CharField(max_length=20,choices=STATUS_CHOICE,default="not_paid")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Claim of {self.user.username} of {self.procedure.name} in {self.practics.name}"
    