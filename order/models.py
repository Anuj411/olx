from django.db import models
from base.models import BaseModel
from product.models import Product


class Order(BaseModel):
    buyer = models.ForeignKey('account.User', on_delete=models.CASCADE, related_name='orders')
    products = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='orders')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=50, choices=[('pending', 'Pending'), ('shipped', 'Shipped'), ('delivered', 'Delivered')])
    ordered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.status


