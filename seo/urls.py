from rest_framework.routers import DefaultRouter
from .views import SeoPageViewSet

router = DefaultRouter()
router.register(r"seo-pages", SeoPageViewSet, basename="seo-pages")

urlpatterns = router.urls
