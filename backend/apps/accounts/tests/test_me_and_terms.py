from datetime import timedelta

import pytest
from django.utils import timezone

from apps.accounts import selectors, services
from apps.accounts.models import TermsVersion

from .factories import UserFactory

pytestmark = pytest.mark.django_db


def new_terms(version="2.0", days_ago=0):
    return TermsVersion.objects.create(
        version=version,
        terms_url="https://hallu.pe/terminos",
        privacy_url="https://hallu.pe/privacidad",
        effective_at=timezone.now() - timedelta(days=days_ago),
    )


def test_me_requires_authentication(api_client):
    assert api_client.get("/api/v1/me/").status_code == 403


def test_me_returns_profile(api_client):
    user = UserFactory(name="Luis")
    services.accept_current_terms(user)
    api_client.force_authenticate(user)

    data = api_client.get("/api/v1/me/").json()

    assert data["name"] == "Luis"
    assert data["email_verified"] is True
    assert data["terms_accepted"] is True


def test_me_patch_updates_name_and_phone(api_client):
    user = UserFactory()
    api_client.force_authenticate(user)

    response = api_client.patch("/api/v1/me/", {"name": "Nuevo", "phone": "999"}, format="json")

    assert response.status_code == 200
    user.refresh_from_db()
    assert (user.name, user.phone) == ("Nuevo", "999")


def test_new_terms_version_requires_acceptance(api_client):
    user = UserFactory()
    services.accept_current_terms(user)
    new_terms("2.0")
    api_client.force_authenticate(user)

    assert api_client.get("/api/v1/me/").json()["terms_accepted"] is False

    response = api_client.post("/api/v1/me/terms/accept/", {"version": "2.0"}, format="json")

    assert response.status_code == 200
    assert response.json()["terms_accepted"] is True


def test_accepting_a_stale_version_is_rejected(api_client):
    user = UserFactory()
    new_terms("2.0")
    api_client.force_authenticate(user)

    response = api_client.post("/api/v1/me/terms/accept/", {"version": "1.0"}, format="json")

    assert response.status_code == 400
    assert not selectors.has_accepted_current_terms(user)


def test_future_terms_are_not_current():
    future = TermsVersion.objects.create(
        version="9.0",
        terms_url="https://hallu.pe/t",
        privacy_url="https://hallu.pe/p",
        effective_at=timezone.now() + timedelta(days=5),
    )
    assert selectors.get_current_terms() != future


def test_current_terms_is_public(api_client):
    response = api_client.get("/api/v1/terms/current/")

    assert response.status_code == 200
    assert response.json()["version"] == "1.0"
