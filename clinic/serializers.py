from rest_framework import serializers
from .models import Doctor, Service, Appointment, Review
from accounts.serializers import UserPublicSerializer


class DoctorSerializer(serializers.ModelSerializer):
    user = UserPublicSerializer(read_only=True)

    class Meta:
        model = Doctor
        fields = (
            "id",
            "user",
            "specialization",
            "experience_years",
            "bio",
            "is_active",
        )


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = (
            "id",
            "title",
            "description",
            "price",
            "duration_minutes",
            "is_active",
        )


class AppointmentSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Appointment
        fields = (
            "id",
            "doctor",
            "service",
            "appointment_date",
            "status",
            "status_display",
            "notes",
        )

    def create(self, validated_data):
        validated_data["patient"] = self.context["request"].user
        return super().create(validated_data)


class ReviewSerializer(serializers.ModelSerializer):
    user = UserPublicSerializer(read_only=True)

    class Meta:
        model = Review
        fields = (
            "id",
            "user",
            "doctor",
            "work",
            "rating",
            "comment",
            "is_approved",
            "created_at",
        )
        read_only_fields = ("is_approved", "created_at")

    def validate(self, attrs):
        # можно требовать обязательно work — если хочешь только на кейсы
        # if not attrs.get("work"):
        #     raise serializers.ValidationError("work обязателен.")
        return attrs

    def create(self, validated_data):
        validated_data["user"] = self.context["request"].user
        # отзывы от пациента уходят на модерацию
        validated_data["is_approved"] = False
        return super().create(validated_data)
