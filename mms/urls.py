from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView, SpectacularJSONAPIView, \
    SpectacularRedocView
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework import permissions

from user.views import CustomLoginView

schema_view = get_schema_view(
    openapi.Info(
        title="Property management system",
        default_version='v1',
        description="API description",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="devnemc@gmail.com"),
        license=openapi.License(name="License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny, ],
)

# Set custom admin site titles
admin.site.site_header = "MMS ADMIN"
admin.site.site_title = "Mazingira Management System"
admin.site.index_title = "Welcome to Mazingira Management Dashboard"
api_version = "api/v1/"
urlpatterns = [
    path('mms-admin-backend/', admin.site.urls),
    path(f'{api_version}', include('configuration.urls')),
    path(f'{api_version}', include('billing.urls')),
    path(f'{api_version}', include('user.urls')),

    path(f'{api_version}auth/', include('dj_rest_auth.urls')),
    path('api-doc/', SpectacularSwaggerView.as_view(url_name='yaml-schema'), name='swagger-schema'),
    path('schema/yaml-schema/', SpectacularAPIView.as_view(), name='yaml-schema'),
    path('schema/json-schema/', SpectacularJSONAPIView.as_view(), name='json-schema'),
    path('schema/swagger-schema/', SpectacularSwaggerView.as_view(url_name='yaml-schema'), name='swagger-schema'),
    path('schema/redoc-schema/', SpectacularRedocView.as_view(url_name='yaml-schema'), name='redoc-schema'),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
