"""URL configuration for locus."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

_core_urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.api.urls")),
    path("api/v1/", include("servidores.api.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
]

_static_urlpatterns = static(
    settings.MEDIA_URL, document_root=settings.MEDIA_ROOT
) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

if getattr(settings, "DJANGO_ENVIRONMENT", "local") != "local":
    _ms_prefix = getattr(
        settings, "MS_PATH", "/sme-sigla-locus-backend"
    ).strip("/")
    urlpatterns = [
        path(f"{_ms_prefix}/", include(_core_urlpatterns)),
    ] + _static_urlpatterns
else:
    urlpatterns = _core_urlpatterns + _static_urlpatterns
