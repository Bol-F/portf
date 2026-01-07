from rest_framework import serializers
from .models import User


class UserPublicSerializer(serializers.ModelSerializer):
    role_display = serializers.CharField(source="get_role_display", read_only=True)

    class Meta:
        model = User
        fields = (
            "id",
            "role",
            "role_display",
            "username",
            "full_name",
            "email",
            "phone",
            "avatar",
        )


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ("username", "email", "password", "full_name", "phone")

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.role = User.Role.PATIENT  # регистрируем только пациента
        user.set_password(password)
        user.save()
        return user
