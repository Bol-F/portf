from rest_framework.routers import DefaultRouter
from .views import BannerViewSet, DiscountViewSet, ProductViewSet, ProductImageViewSet

router = DefaultRouter()
router.register(r"banners", BannerViewSet, basename="banners")
router.register(r"discounts", DiscountViewSet, basename="discounts")
router.register(r"products", ProductViewSet, basename="products")
router.register(r"product-images", ProductImageViewSet, basename="product-images")

urlpatterns = router.urls
