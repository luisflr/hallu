import pytest
from rest_framework.test import APIRequestFactory, force_authenticate
from rest_framework.views import APIView

from apps.accounts import services
from apps.accounts.models import User
from apps.core.permissions import HasAcceptedCurrentTerms, IsVerified

from .factories import UserFactory

pytestmark = pytest.mark.django_db


class ProtectedView(APIView):
    permission_classes = [IsVerified, HasAcceptedCurrentTerms]

    def post(self, request):
        from rest_framework.response import Response

        return Response({"ok": True})


def call(user):
    request = APIRequestFactory().post("/fake/")
    force_authenticate(request, user=user)
    return ProtectedView.as_view()(request)


def test_unverified_user_is_rejected():
    user = UserFactory(verified=False)
    services.accept_current_terms(user)
    assert call(user).status_code == 403


def test_user_without_current_terms_is_rejected():
    user = UserFactory()
    assert call(user).status_code == 403


def test_verified_user_with_terms_passes():
    user = UserFactory()
    services.accept_current_terms(user)
    assert call(user).status_code == 200


def test_health_is_public(api_client):
    assert api_client.get("/api/v1/health/").json() == {"status": "ok"}


def test_csrf_endpoint_sets_cookie(client):
    response = client.get("/api/v1/csrf/")
    assert response.status_code == 204
    assert "csrftoken" in response.cookies


def test_user_manager_normalizes_email_and_requires_it():
    user = User.objects.create_user("Ana@Example.COM", "x-clave-123", name="Ana")
    assert user.email == "ana@example.com"
    with pytest.raises(ValueError):
        User.objects.create_user("", "x", name="Sin correo")


def test_create_superuser_sets_flags():
    admin = User.objects.create_superuser("admin@hallu.pe", "clave-admin-123", name="Admin")
    assert admin.is_staff and admin.is_superuser
