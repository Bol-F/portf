from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet, ServiceViewSet, AppointmentViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r"doctors", DoctorViewSet, basename="doctors")
router.register(r"services", ServiceViewSet, basename="services")
router.register(r"appointments", AppointmentViewSet, basename="appointments")
router.register(r"reviews", ReviewViewSet, basename="reviews")

urlpatterns = router.urls
