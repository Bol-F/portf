from django.contrib import admin
from django.utils import timezone

from .models import Doctor, Service, Appointment, Review


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "specialization", "experience_years", "is_active")
    list_filter = ("is_active", "specialization")
    search_fields = (
        "user__username",
        "user__email",
        "user__full_name",
        "specialization",
    )
    autocomplete_fields = ("user",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "duration_minutes", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    ordering = ("title",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("id", "appointment_date", "status", "patient", "doctor", "service")
    list_filter = ("status", "service", "doctor")
    search_fields = (
        "patient__username",
        "patient__email",
        "patient__full_name",
        "notes",
    )
    autocomplete_fields = ("patient", "doctor", "service")
    date_hierarchy = "appointment_date"
    ordering = ("-appointment_date",)


@admin.action(description="Approve selected reviews")
def approve_reviews(modeladmin, request, queryset):
    queryset.update(is_approved=True)


@admin.action(description="Unapprove selected reviews")
def unapprove_reviews(modeladmin, request, queryset):
    queryset.update(is_approved=False)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "created_at",
        "rating",
        "is_approved",
        "user",
        "doctor",
        "work",
    )
    list_filter = ("is_approved", "rating", "doctor")
    search_fields = (
        "user__username",
        "user__email",
        "comment",
        "doctor__user__full_name",
    )
    autocomplete_fields = ("user", "doctor", "work")
    date_hierarchy = "created_at"
    actions = [approve_reviews, unapprove_reviews]
