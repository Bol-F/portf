from django.db import models
from clinic.models import Service

from django.utils.translation import gettext_lazy as _


class Banner(models.Model):
    class Position(models.TextChoices):
        HOME = "home", _("Home")
        SERVICES = "services", _("Services")
        OFFERS = "offers", _("Offers")

    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="banners/")
    link_url = models.URLField(blank=True)
    position = models.CharField(
        max_length=20, choices=Position.choices, default=Position.HOME
    )
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title


class Discount(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    discount_percent = models.PositiveSmallIntegerField(null=True, blank=True)  # 0..100
    discount_price = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )

    start_date = models.DateField()
    end_date = models.DateField()

    is_active = models.BooleanField(default=True)
    services = models.ManyToManyField(
        Service, through="DiscountService", related_name="discounts"
    )

    def __str__(self):
        return self.title


class DiscountService(models.Model):
    discount = models.ForeignKey(Discount, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("discount", "service")

    def __str__(self):
        return f"{self.discount_id} -> {self.service_id}"


class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="products/", null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class ProductImage(models.Model):
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="products/gallery/")

    def __str__(self):
        return f"ProductImage {self.product_id}"
