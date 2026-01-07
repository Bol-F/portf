from rest_framework import viewsets, permissions
from .models import ContactRequest
from .serializers import ContactRequestSerializer
from clinic.permissions import IsAdmin


class ContactRequestViewSet(viewsets.ModelViewSet):
    serializer_class = ContactRequestSerializer
    queryset = ContactRequest.objects.all()

    def get_permissions(self):
        # любой может создать заявку
        if self.action == "create":
            return [permissions.AllowAny()]
        # читать/удалять — только admin
        return [permissions.IsAuthenticated(), IsAdmin()]
