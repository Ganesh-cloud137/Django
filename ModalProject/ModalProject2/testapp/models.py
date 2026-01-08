from django.db import models

# Create your models here.
class Product(models.Model):


    STATUS_CHOICES=[
        ("MB","Mobile"),
        ("LP","Laptop"),
        ("CL","Clothes"),
        ("ST","Stationary"),
    ]
    pid=models.IntegerField()
    pname=models.CharField(max_length=50)
    price=models.FloatField()
    insurance=models.BooleanField(default=True)
    mfg=models.DateField(auto_now_add=True)
    category=models.CharField(max_length=2,choices=STATUS_CHOICES,default="MB")
