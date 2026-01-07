from django.contrib import admin
from .models import SeoPage


@admin.register(SeoPage)
class SeoPageAdmin(admin.ModelAdmin):
    list_display = ("id", "page", "meta_title")
    search_fields = ("page", "meta_title", "meta_description")
    ordering = ("page",)
