from django.db import models


class SeoPage(models.Model):
    page = models.CharField(
        max_length=120, unique=True
    )  # например: "home", "services", "doctor_detail"
    meta_title = models.CharField(max_length=200)
    meta_description = models.TextField(blank=True)

    def __str__(self):
        return self.page
