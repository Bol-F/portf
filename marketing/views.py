from rest_framework import viewsets, permissions
from django.utils import timezone
from .models import Banner, Discount, Product, ProductImage
from .serializers import (
    BannerSerializer,
    DiscountSerializer,
    ProductSerializer,
    ProductImageSerializer,
)
from clinic.permissions import IsAdmin


class BannerViewSet(viewsets.ModelViewSet):
    serializer_class = BannerSerializer
    queryset = Banner.objects.all()

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]

    def get_queryset(self):
        qs = super().get_queryset()
        if not (
            self.request.user
            and self.request.user.is_authenticated
            and self.request.user.role == "admin"
        ):
            qs = qs.filter(is_active=True)
        position = self.request.query_params.get("position")
        if position:
            qs = qs.filter(position=position)
        return qs


class DiscountViewSet(viewsets.ModelViewSet):
    serializer_class = DiscountSerializer
    queryset = Discount.objects.prefetch_related("services").all()

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]

    def get_queryset(self):
        qs = super().get_queryset()
        if not (
            self.request.user
            and self.request.user.is_authenticated
            and self.request.user.role == "admin"
        ):
            today = timezone.localdate()
            qs = qs.filter(is_active=True, start_date__lte=today, end_date__gte=today)
        service = self.request.query_params.get("service")
        if service:
            qs = qs.filter(services__id=service)
        return qs.distinct()


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    queryset = Product.objects.prefetch_related("images").all()

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]

    def get_queryset(self):
        qs = super().get_queryset()
        if not (
            self.request.user
            and self.request.user.is_authenticated
            and self.request.user.role == "admin"
        ):
            qs = qs.filter(is_active=True)
        search = self.request.query_params.get("search")
        if search:
            qs = qs.filter(title__icontains=search)
        return qs


class ProductImageViewSet(viewsets.ModelViewSet):
    serializer_class = ProductImageSerializer
    queryset = ProductImage.objects.select_related("product").all()

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated(), IsAdmin()]

    def get_queryset(self):
        qs = super().get_queryset()
        product = self.request.query_params.get("product")
        if product:
            qs = qs.filter(product_id=product)
        return qs
