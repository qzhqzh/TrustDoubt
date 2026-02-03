from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TrustItemViewSet

router = DefaultRouter()
router.register(r'trust-items', TrustItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
]