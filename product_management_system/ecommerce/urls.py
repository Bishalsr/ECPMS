from django.urls import path,include
from rest_framework import routers
from .views import CategoryViewSet,ProductViewSet,ProductDetailViewSet,ProductVariantViewSet,ProductTagViewSet,TagViewSet,ReviewViewSet,ProductImageViewSet

router = routers.DefaultRouter()


router.register(r'category',CategoryViewSet)
router.register(r'product',ProductViewSet)
router.register(r'productdetail',ProductDetailViewSet)
router.register(r'productvariant',ProductVariantViewSet)
router.register(r'producttag',ProductTagViewSet)
router.register(r'tag',TagViewSet)
router.register(r'review',ReviewViewSet)
router.register(r'productimage',ProductImageViewSet)


urlpatterns = [
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework'))
]
