from django.contrib import admin
from django.urls import include, path

from apps.core.views import CsrfView, HealthView

api_v1 = [
    path("health/", HealthView.as_view(), name="health"),
    path("csrf/", CsrfView.as_view(), name="csrf"),
    path("", include("apps.accounts.api.urls")),
]

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include(api_v1)),
    # Endpoints de cuentas (registro, ingreso, verificación, Google) para el frontend.
    path("_allauth/", include("allauth.headless.urls")),
    # Retornos de proveedores (Google) que allauth necesita aun en modo headless.
    path("accounts/", include("allauth.urls")),
]
