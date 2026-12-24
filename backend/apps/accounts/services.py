"""Escrituras y reglas del dominio de cuentas.

Las vistas y los formularios solo llaman a estas funciones.
"""

from django.core.exceptions import ValidationError

from . import selectors
from .models import TermsAcceptance, User


class TermsNotConfiguredError(Exception):
    """No hay una versión vigente de términos cargada por el admin."""


def accept_current_terms(user: User, version: str | None = None) -> TermsAcceptance:
    """Registra que el usuario acepta la versión vigente. Si se envía `version`, debe coincidir."""
    current = selectors.get_current_terms()
    if current is None:
        raise TermsNotConfiguredError
    if version is not None and version != current.version:
        raise ValidationError("La versión de términos no es la vigente.", code="stale_terms")
    acceptance, _ = TermsAcceptance.objects.get_or_create(user=user, terms_version=current)
    return acceptance


def update_profile(user: User, *, name: str | None = None, phone: str | None = None) -> User:
    fields = []
    if name is not None:
        user.name = name.strip()
        fields.append("name")
    if phone is not None:
        user.phone = phone.strip()
        fields.append("phone")
    if fields:
        user.full_clean(validate_unique=False, exclude=["password"])
        user.save(update_fields=fields)
    return user
