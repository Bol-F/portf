from rest_framework import viewsets, permissions
from .models import SeoPage
from .serializers import SeoPageSerializer
from clinic.permissions import IsAdmin


class SeoPageViewSet(viewsets.ModelViewSet):
    serializer_class = SeoPageSerializer
    queryset = SeoPage.objects.all()

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]
