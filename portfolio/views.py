from rest_framework import viewsets, permissions
from django.db.models import Avg, Q

from .models import Work, WorkImage
from .serializers import WorkSerializer, WorkImageSerializer
from .permissions import IsAdminOrDoctorOwner
from clinic.models import Doctor, Service


class WorkViewSet(viewsets.ModelViewSet):
    serializer_class = WorkSerializer
    permission_classes = [IsAdminOrDoctorOwner]

    def get_queryset(self):
        qs = (
            Work.objects.select_related("doctor__user", "service")
            .prefetch_related("images")
            .annotate(
                avg_rating=Avg("reviews__rating", filter=Q(reviews__is_approved=True))
            )
        )

        # Фильтры:
        doctor = self.request.query_params.get("doctor")
        service = self.request.query_params.get("service")
        search = self.request.query_params.get("search")
        ordering = self.request.query_params.get(
            "ordering"
        )  # created_at | -created_at | avg_rating | -avg_rating

        if doctor:
            qs = qs.filter(doctor_id=doctor)
        if service:
            qs = qs.filter(service_id=service)
        if search:
            qs = qs.filter(
                Q(title__icontains=search) | Q(description__icontains=search)
            )

        if ordering in ("created_at", "-created_at", "avg_rating", "-avg_rating"):
            qs = qs.order_by(ordering)

        return qs

    def perform_create(self, serializer):
        user = self.request.user

        # admin может указать doctor_id, доктор — только себя
        if user.role == "admin":
            doctor_id = serializer.validated_data.pop("doctor_id", None)
            service_id = serializer.validated_data.pop("service_id")

            doctor = (
                Doctor.objects.get(id=doctor_id)
                if doctor_id
                else Doctor.objects.get(user=user)
            )
            service = Service.objects.get(id=service_id)
            serializer.save(doctor=doctor, service=service)
            return

        # doctor
        doctor = Doctor.objects.get(user=user)
        service_id = serializer.validated_data.pop("service_id")
        service = Service.objects.get(id=service_id)
        serializer.save(doctor=doctor, service=service)


class WorkImageViewSet(viewsets.ModelViewSet):
    queryset = WorkImage.objects.select_related("work").all()
    serializer_class = WorkImageSerializer
    permission_classes = [IsAdminOrDoctorOwner]

    def get_queryset(self):
        qs = super().get_queryset()
        work = self.request.query_params.get("work")
        if work:
            qs = qs.filter(work_id=work)
        return qs

    def perform_create(self, serializer):
        serializer.save()
