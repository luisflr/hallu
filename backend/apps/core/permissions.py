"""Permisos comunes. Las reglas se aplican siempre en la API (constitución, principio 1)."""

from rest_framework.permissions import BasePermission

from apps.accounts import selectors


class IsVerified(BasePermission):
    message = "Verifica tu correo para continuar."

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and selectors.is_email_verified(user))


class HasAcceptedCurrentTerms(BasePermission):
    message = "Acepta los términos vigentes para continuar."

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and selectors.has_accepted_current_terms(user))
