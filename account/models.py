
from django.db import models
from base.models import BaseModel
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    role = models.CharField(max_length=50, choices=[('buyer', 'Buyer'), ('seller', 'Seller')])

    REQUIRED_FIELDS = ['email']


class Seller(BaseModel):
    company_name = models.CharField(max_length=255)
    company_address = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='seller_profile')

    class Meta:
        verbose_name = 'Seller'
        verbose_name_plural = 'Sellers'


class Buyer(BaseModel):
    shipping_address = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='buyer_profile')

    class Meta:
        verbose_name = 'Buyer'
        verbose_name_plural = 'Buyers'



