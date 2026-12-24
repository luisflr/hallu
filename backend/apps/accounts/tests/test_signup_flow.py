import re
from urllib.parse import unquote

import pytest
from django.core import mail

from apps.accounts import selectors
from apps.accounts.models import TermsAcceptance, User

SIGNUP_URL = "/_allauth/browser/v1/auth/signup"
LOGIN_URL = "/_allauth/browser/v1/auth/login"
VERIFY_URL = "/_allauth/browser/v1/auth/email/verify"

pytestmark = pytest.mark.django_db


def signup(client, **overrides):
    payload = {
        "email": "ana@example.com",
        "password": "una-clave-larga-2026",
        "name": "Ana Quispe",
        "phone": "987654321",
        "accept_terms": True,
    }
    payload.update(overrides)
    return client.post(SIGNUP_URL, payload, content_type="application/json")


def verification_key_from_outbox() -> str:
    body = mail.outbox[-1].body
    match = re.search(r"/verificar-correo/([^\s]+)", body)
    assert match, body
    return unquote(match.group(1))


def test_signup_creates_unverified_user_with_terms_and_sends_email(client):
    response = signup(client)

    assert response.status_code == 401  # flujo pendiente: verificar correo
    flows = [flow["id"] for flow in response.json()["data"]["flows"]]
    assert "verify_email" in flows

    user = User.objects.get(email="ana@example.com")
    assert user.name == "Ana Quispe"
    assert user.phone == "987654321"
    assert not selectors.is_email_verified(user)
    assert TermsAcceptance.objects.filter(user=user).count() == 1
    assert len(mail.outbox) == 1
    assert mail.outbox[0].subject == "Hallu: Confirma tu correo"
    assert "Hola, Ana Quispe" in mail.outbox[0].body
    assert "http://localhost:3000/verificar-correo/" in mail.outbox[0].body


def test_signup_requires_terms(client):
    response = signup(client, accept_terms=False)

    assert response.status_code == 400
    assert not User.objects.filter(email="ana@example.com").exists()


def test_signup_requires_name(client):
    response = signup(client, name="")

    assert response.status_code == 400


def test_login_is_blocked_until_email_is_verified(client):
    signup(client)
    client.logout()

    response = client.post(
        LOGIN_URL,
        {"email": "ana@example.com", "password": "una-clave-larga-2026"},
        content_type="application/json",
    )

    assert response.status_code == 401
    assert client.get("/api/v1/me/").status_code == 403


def test_verifying_email_logs_in_and_me_shows_verified(client):
    signup(client)
    key = verification_key_from_outbox()

    response = client.post(VERIFY_URL, {"key": key}, content_type="application/json")

    assert response.status_code == 200
    me = client.get("/api/v1/me/").json()
    assert me["email"] == "ana@example.com"
    assert me["email_verified"] is True
    assert me["terms_accepted"] is True


def test_duplicate_email_does_not_reveal_account(client):
    signup(client)
    client.logout()
    mail.outbox.clear()

    response = signup(client, name="Otra Persona")

    # Con prevención de enumeración, la respuesta es la misma que en un registro nuevo.
    assert response.status_code == 401
    assert User.objects.filter(email="ana@example.com").count() == 1


def test_password_reset_sends_link_to_frontend(client):
    signup(client)
    client.logout()
    mail.outbox.clear()

    response = client.post(
        "/_allauth/browser/v1/auth/password/request",
        {"email": "ana@example.com"},
        content_type="application/json",
    )

    assert response.status_code == 200
    assert "http://localhost:3000/recuperar-clave/" in mail.outbox[0].body
