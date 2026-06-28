from django.contrib import admin
from .models import Product, CartItem

# Dono models ko register kar rahe hain
admin.site.register(Product)
admin.site.register(CartItem)