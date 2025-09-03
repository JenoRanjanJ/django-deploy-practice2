from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "brand", "is_available")
    search_fields = ("name", "brand")
    list_filter = ("is_available", "brand")
