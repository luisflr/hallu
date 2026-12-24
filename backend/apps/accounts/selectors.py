"""Consultas de solo lectura del dominio de cuentas."""

from allauth.account.models import EmailAddress
from django.utils import timezone

from .models import TermsAcceptance, TermsVersion, User


def get_current_terms() -> TermsVersion | None:
    return (
        TermsVersion.objects.filter(effective_at__lte=timezone.now())
        .order_by("-effective_at")
        .first()
    )


def has_accepted_current_terms(user: User) -> bool:
    current = get_current_terms()
    if current is None:
        return True
    return TermsAcceptance.objects.filter(user=user, terms_version=current).exists()


def is_email_verified(user: User) -> bool:
    return EmailAddress.objects.filter(user=user, email__iexact=user.email, verified=True).exists()
