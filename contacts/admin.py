from django.contrib import admin
from .models import ContactRequest


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ("id", "created_at", "name", "phone")
    search_fields = ("name", "phone", "message")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
