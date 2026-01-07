from rest_framework.routers import DefaultRouter
from .views import WorkViewSet, WorkImageViewSet

router = DefaultRouter()
router.register(r"works", WorkViewSet, basename="works")
router.register(r"work-images", WorkImageViewSet, basename="work-images")

urlpatterns = router.urls
