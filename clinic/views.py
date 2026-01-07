from django.db.models import Q
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from .models import Doctor, Service, Appointment, Review
from .permissions import IsAdmin
from .serializers import (
    DoctorSerializer,
    ServiceSerializer,
    AppointmentSerializer,
    ReviewSerializer,
)


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.select_related("user").all()
    serializer_class = DoctorSerializer

    def get_permissions(self):
        if self.request.method in ("GET",):
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

    def get_permissions(self):
        if self.request.method in ("GET",):
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related("patient", "doctor", "service").all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        qs = super().get_queryset()

        # admin видит всё
        if user.role == "admin":
            return qs

        # doctor видит свои записи
        if user.role == "doctor":
            return qs.filter(doctor__user=user)

        # patient видит свои записи
        return qs.filter(patient=user)

    def perform_create(self, serializer):
        if self.request.user.role != "patient":
            # только пациент создаёт запись
            raise permissions.PermissionDenied("Only patients can create appointments.")
        serializer.save(patient=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related("user", "doctor", "work").all()
    serializer_class = ReviewSerializer

    def get_permissions(self):
        # list/retrieve — всем можно
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        # всё остальное требует логин
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        qs = super().get_queryset()

        # публично — только approved
        if not (self.request.user and self.request.user.is_authenticated):
            return qs.filter(is_approved=True)

        user = self.request.user

        # admin — всё
        if user.role == "admin":
            return qs

        # patient — свои + approved
        if user.role == "patient":
            return qs.filter(Q(is_approved=True) | Q(user=user))

        # doctor — только approved по себе
        if user.role == "doctor":
            return qs.filter(is_approved=True, doctor__user=user)

        return qs.filter(is_approved=True)

    def perform_create(self, serializer):
        user = self.request.user

        if user.role == "admin":
            # админ может создавать как угодно
            serializer.save(
                is_approved=True
            )  # можешь убрать, если хочешь чтобы тоже шло на модерацию
            return

        if user.role != "patient":
            raise PermissionDenied("Only patients can create reviews.")

        serializer.save(user=user, is_approved=False)

    def perform_update(self, serializer):
        user = self.request.user
        review = self.get_object()

        if user.role == "admin":
            serializer.save()
            return

        # patient может менять только свой отзыв
        if user.role == "patient" and review.user_id == user.id:
            # запретим пациенту менять is_approved руками
            serializer.save(is_approved=review.is_approved, user=review.user)
            return

        raise PermissionDenied("You cannot update this review.")

    def perform_destroy(self, instance):
        user = self.request.user

        if user.role == "admin":
            instance.delete()
            return

        if user.role == "patient" and instance.user_id == user.id:
            instance.delete()
            return

        raise PermissionDenied("You cannot delete this review.")

    @action(detail=True, methods=["patch"])
    def approve(self, request, pk=None):
        if request.user.role != "admin":
            raise PermissionDenied("Only admin can approve reviews.")

        review = self.get_object()
        review.is_approved = True
        review.save(update_fields=["is_approved"])
        return Response({"status": "approved"}, status=status.HTTP_200_OK)

    @action(detail=True, methods=["patch"])
    def unapprove(self, request, pk=None):
        if request.user.role != "admin":
            raise PermissionDenied("Only admin can unapprove reviews.")

        review = self.get_object()
        review.is_approved = False
        review.save(update_fields=["is_approved"])
        return Response({"status": "unapproved"}, status=status.HTTP_200_OK)
