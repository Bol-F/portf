from django.contrib import admin
from .models import Banner, Discount, DiscountService, Product, ProductImage


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "position", "is_active", "sort_order", "created_at")
    list_filter = ("position", "is_active")
    search_fields = ("title",)
    ordering = ("sort_order", "-created_at")


class DiscountServiceInline(admin.TabularInline):
    model = DiscountService
    extra = 1
    autocomplete_fields = ("service",)


@admin.register(Discount)
class DiscountAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "is_active",
        "start_date",
        "end_date",
        "discount_percent",
        "discount_price",
    )
    list_filter = ("is_active", "start_date", "end_date")
    search_fields = ("title", "description")
    date_hierarchy = "start_date"
    inlines = [DiscountServiceInline]


@admin.register(DiscountService)
class DiscountServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "discount", "service")
    autocomplete_fields = ("discount", "service")
    search_fields = ("discount__title", "service__title")


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    date_hierarchy = "created_at"
    inlines = [ProductImageInline]


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ("id", "product")
    autocomplete_fields = ("product",)
