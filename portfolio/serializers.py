from rest_framework import serializers

from clinic.serializers import DoctorSerializer, ServiceSerializer
from .models import WorkImage, Work


class WorkImageSerializer(serializers.ModelSerializer):
    type_display = serializers.CharField(source="get_type_display", read_only=True)
    image_url = serializers.SerializerMethodField(read_only=True)

    # чтобы принимать work_id при создании
    work = serializers.PrimaryKeyRelatedField(queryset=Work.objects.all())

    class Meta:
        model = WorkImage
        fields = ("id", "work", "type", "type_display", "image", "image_url")

    def get_image_url(self, obj):
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class WorkSerializer(serializers.ModelSerializer):
    doctor = DoctorSerializer(read_only=True)
    service = ServiceSerializer(read_only=True)

    doctor_id = serializers.IntegerField(write_only=True, required=False)
    service_id = serializers.IntegerField(write_only=True, required=True)

    before_images = serializers.SerializerMethodField()
    after_images = serializers.SerializerMethodField()
    avg_rating = serializers.FloatField(read_only=True)

    class Meta:
        model = Work
        fields = (
            "id",
            "doctor",
            "service",
            "doctor_id",
            "service_id",
            "title",
            "description",
            "created_at",
            "before_images",
            "after_images",
            "avg_rating",
        )

    def get_before_images(self, obj):
        qs = obj.images.filter(type="before")
        return WorkImageSerializer(qs, many=True, context=self.context).data

    def get_after_images(self, obj):
        qs = obj.images.filter(type="after")
        return WorkImageSerializer(qs, many=True, context=self.context).data
