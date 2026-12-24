from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter


class AccountAdapter(DefaultAccountAdapter):
    def is_open_for_signup(self, request):
        return True


class SocialAccountAdapter(DefaultSocialAccountAdapter):
    """Cuentas creadas con Google: quedan verificadas y deben aceptar términos al entrar."""

    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)
        full_name = " ".join(
            part for part in [data.get("first_name"), data.get("last_name")] if part
        ).strip()
        user.name = full_name or data.get("name") or (user.email or "").split("@")[0]
        return user
