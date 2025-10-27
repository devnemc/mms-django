from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, CustomLoginView
api_version = "v1/"

router = DefaultRouter(trailing_slash=False)
router.register(r'user', UserViewSet)

urlpatterns = [
    path(f'auth/login', CustomLoginView.as_view(), name='custom_login'),
    path(f'', include(router.urls)),
]
