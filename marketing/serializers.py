from rest_framework import serializers
from django.utils import timezone
from .models import Banner, Discount, Product, ProductImage
from clinic.models import Service
from clinic.serializers import ServiceSerializer


class BannerSerializer(serializers.ModelSerializer):
    position_display = serializers.CharField(
        source="get_position_display", read_only=True
    )

    class Meta:
        model = Banner
        fields = ("id", "title", "position", "position_display", "image", "link_url")

    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class DiscountSerializer(serializers.ModelSerializer):
    services = ServiceSerializer(many=True, read_only=True)
    service_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Service.objects.all(), write_only=True, required=False
    )
    is_current = serializers.SerializerMethodField()

    class Meta:
        model = Discount
        fields = (
            "id",
            "title",
            "description",
            "discount_percent",
            "discount_price",
            "start_date",
            "end_date",
            "is_active",
            "is_current",
            "services",
            "service_ids",
        )

    def get_is_current(self, obj):
        today = timezone.localdate()
        return obj.is_active and obj.start_date <= today <= obj.end_date

    def create(self, validated_data):
        service_ids = validated_data.pop("service_ids", [])
        discount = super().create(validated_data)
        if service_ids:
            discount.services.set(service_ids)
        return discount

    def update(self, instance, validated_data):
        service_ids = validated_data.pop("service_ids", None)
        instance = super().update(instance, validated_data)
        if service_ids is not None:
            instance.services.set(service_ids)
        return instance


class ProductImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProductImage
        fields = ("id", "image", "image_url")

    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class ProductSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    images = ProductImageSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = (
            "id",
            "title",
            "description",
            "price",
            "image",
            "image_url",
            "images",
            "is_active",
            "created_at",
        )

    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None
