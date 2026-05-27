from django.contrib import admin
from .models import Customer, Product, Cart


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone")
    search_fields = ("full_name", "email", "phone")
    list_filter = ("full_name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price")
    search_fields = ("name",)
    list_filter = ("price",)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "status", "created_at", "products_count")
    list_filter = ("status", "created_at", "customer")
    search_fields = ("customer__full_name", "customer__email", "products__name")
    filter_horizontal = ("products",)
    ordering = ("-created_at",)

    @admin.display(description="Количество товаров", ordering="created_at")
    def products_count(self, obj):
        return obj.products.count()

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("products", "customer")