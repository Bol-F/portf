from django.db import models
from clinic.models import Doctor, Service


class Work(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="works")
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name="works")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


from django.utils.translation import gettext_lazy as _


class WorkImage(models.Model):
    class ImageType(models.TextChoices):
        BEFORE = "before", _("Before")
        AFTER = "after", _("After")

    work = models.ForeignKey(Work, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="works/")
    type = models.CharField(max_length=10, choices=ImageType.choices)

    def __str__(self):
        return f"{self.work_id} {self.type}"
