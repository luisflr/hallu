from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import UserManager


class User(AbstractUser):
    """Una sola cuenta por persona: puede ser cliente y dueño de empresas a la vez (spec 001)."""

    username = None
    first_name = None
    last_name = None
    email = models.EmailField("correo", unique=True)
    name = models.CharField("nombre", max_length=150)
    phone = models.CharField("celular", max_length=20, blank=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    objects = UserManager()

    class Meta:
        verbose_name = "usuario"
        verbose_name_plural = "usuarios"

    def __str__(self) -> str:
        return self.email


class TermsVersion(models.Model):
    """Versión de los términos y de la política de privacidad (Ley 29733)."""

    version = models.CharField(max_length=20, unique=True)
    terms_url = models.URLField("URL de términos")
    privacy_url = models.URLField("URL de privacidad")
    effective_at = models.DateTimeField("vigente desde")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "versión de términos"
        verbose_name_plural = "versiones de términos"
        ordering = ["-effective_at"]

    def __str__(self) -> str:
        return self.version


class TermsAcceptance(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="terms_acceptances"
    )
    terms_version = models.ForeignKey(TermsVersion, on_delete=models.PROTECT)
    accepted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "aceptación de términos"
        verbose_name_plural = "aceptaciones de términos"
        constraints = [
            models.UniqueConstraint(
                fields=["user", "terms_version"], name="unique_terms_acceptance"
            )
        ]

    def __str__(self) -> str:
        return f"{self.user} · {self.terms_version}"
