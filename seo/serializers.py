from rest_framework import serializers
from .models import SeoPage


class SeoPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SeoPage
        fields = ("id", "page", "meta_title", "meta_description")
