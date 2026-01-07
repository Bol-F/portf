from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q

from .models import Doctor, Service, Appointment, Review
from .serializers import (
    DoctorSerializer,
    ServiceSerializer,
    AppointmentSerializer,
    ReviewSerializer,
)
from .permissions import IsAdmin, IsDoctor, IsPatient, ReadOnly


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
        if self.action in ("list", "retrieve"):
            return [permissions.AllowAny()]
        if self.action == "approve":
            return [permissions.IsAuthenticated(), IsAdmin()]
        return [permissions.IsAuthenticated(), IsPatient()]

    def get_queryset(self):
        qs = super().get_queryset()

        # публично — только одобренные
        if not (self.request.user and self.request.user.is_authenticated):
            return qs.filter(is_approved=True)

        # admin — всё
        if self.request.user.role == "admin":
            return qs

        # patient — свои + одобренные
        if self.request.user.role == "patient":
            return qs.filter(Q(is_approved=True) | Q(user=self.request.user))

        # doctor — одобренные по себе
        if self.request.user.role == "doctor":
            return qs.filter(is_approved=True, doctor__user=self.request.user)

        return qs.filter(is_approved=True)

    @action(detail=True, methods=["patch"])
    def approve(self, request, pk=None):
        review = self.get_object()
        review.is_approved = True
        review.save(update_fields=["is_approved"])
        return Response({"status": "approved"}, status=status.HTTP_200_OK)
