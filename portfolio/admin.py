from django.contrib import admin
from .models import Work, WorkImage


class WorkImageInline(admin.TabularInline):
    model = WorkImage
    extra = 1


@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "doctor", "service", "created_at")
    list_filter = ("service", "doctor")
    search_fields = (
        "title",
        "description",
        "doctor__user__full_name",
        "service__title",
    )
    autocomplete_fields = ("doctor", "service")
    date_hierarchy = "created_at"
    inlines = [WorkImageInline]


@admin.register(WorkImage)
class WorkImageAdmin(admin.ModelAdmin):
    list_display = ("id", "work", "type")
    list_filter = ("type",)
    search_fields = ("work__title",)
    autocomplete_fields = ("work",)
