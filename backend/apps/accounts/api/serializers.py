from rest_framework import serializers

from apps.accounts import selectors
from apps.accounts.models import TermsVersion, User


class TermsVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TermsVersion
        fields = ["version", "terms_url", "privacy_url", "effective_at"]


class MeSerializer(serializers.ModelSerializer):
    email_verified = serializers.SerializerMethodField()
    terms_accepted = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "email", "name", "phone", "email_verified", "terms_accepted"]
        read_only_fields = ["id", "email"]

    def get_email_verified(self, user) -> bool:
        return selectors.is_email_verified(user)

    def get_terms_accepted(self, user) -> bool:
        return selectors.has_accepted_current_terms(user)


class ProfileUpdateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=150, required=False, allow_blank=False)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True)


class AcceptTermsSerializer(serializers.Serializer):
    version = serializers.CharField(max_length=20)
