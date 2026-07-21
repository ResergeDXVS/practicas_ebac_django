from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TestAPIView, TestViewset

router = DefaultRouter()
router.register("test-viewset",TestViewset, basename="test-viewset")

urlpatterns = [
    path("",TestAPIView.as_view()),
    path("",include(router.urls)),
]