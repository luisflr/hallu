from django import forms

from . import selectors, services


class SignupForm(forms.Form):
    """Campos extra del registro con correo (spec 001, FR-001 y FR-004)."""

    name = forms.CharField(label="Nombre", max_length=150)
    phone = forms.CharField(label="Celular", max_length=20, required=False)
    accept_terms = forms.BooleanField(
        label="Acepto los términos y la política de privacidad",
        error_messages={"required": "Debes aceptar los términos y la política de privacidad."},
    )

    def clean_accept_terms(self):
        if selectors.get_current_terms() is None:
            raise forms.ValidationError("Los términos aún no están disponibles. Intenta más tarde.")
        return self.cleaned_data["accept_terms"]

    def signup(self, request, user):
        services.update_profile(
            user,
            name=self.cleaned_data["name"],
            phone=self.cleaned_data.get("phone", ""),
        )
        services.accept_current_terms(user)
