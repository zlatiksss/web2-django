from django.db import models


class Customer(models.Model):
    full_name = models.CharField("ФИО", max_length=255)
    email = models.EmailField("Email", unique=True)
    phone = models.CharField("Телефон", max_length=20, blank=True)

    def __str__(self):
        return self.full_name


class Product(models.Model):
    name = models.CharField("Название", max_length=255)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Cart(models.Model):
    STATUS_CHOICES = [
        ("new", "Новая"),
        ("processing", "В обработке"),
        ("done", "Завершена"),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="carts", verbose_name="Покупатель")
    products = models.ManyToManyField(Product, related_name="carts", verbose_name="Товары")
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="new")

    def __str__(self):
        return f"Корзина #{self.pk} — {self.customer}"

    @property
    def products_count(self):
        return self.products.count()
