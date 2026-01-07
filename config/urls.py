from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.contrib import admin

admin.site.site_header = "Dental Clinic Admin"
admin.site.site_title = "Dental Admin"
admin.site.index_title = "Management"


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("clinic.urls")),
    path("api/", include("portfolio.urls")),
    path("api/", include("marketing.urls")),
    path("api/", include("contacts.urls")),
    path("api/", include("seo.urls")),
    # OpenAPI schema (json)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    # Swagger UI
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    # ReDoc
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
