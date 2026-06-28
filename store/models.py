from django.db import models
from django.contrib.auth.models import User

# 1. Product Model (Dukaan ke products ke liye)
class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image_url = models.URLField(max_length=500, default="https://via.placeholder.com/150")
    stock = models.IntegerField(default=10)

    def __str__(self):
        return self.name

# 2. CartItem Model (Shopping Cart/Trolley ke liye)
class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        return self.quantity * self.product.price