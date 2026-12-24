from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import status
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts import selectors, services

from .serializers import (
    AcceptTermsSerializer,
    MeSerializer,
    ProfileUpdateSerializer,
    TermsVersionSerializer,
)


class MeView(APIView):
    def get(self, request):
        return Response(MeSerializer(request.user).data)

    def patch(self, request):
        serializer = ProfileUpdateSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        try:
            services.update_profile(request.user, **serializer.validated_data)
        except DjangoValidationError as exc:
            raise ValidationError(exc.message_dict) from exc
        return Response(MeSerializer(request.user).data)


class CurrentTermsView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        terms = selectors.get_current_terms()
        if terms is None:
            raise NotFound("No hay términos vigentes.")
        return Response(TermsVersionSerializer(terms).data)


class AcceptTermsView(APIView):
    def post(self, request):
        serializer = AcceptTermsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            services.accept_current_terms(request.user, serializer.validated_data["version"])
        except services.TermsNotConfiguredError as exc:
            raise NotFound("No hay términos vigentes.") from exc
        except DjangoValidationError as exc:
            raise ValidationError({"version": exc.messages}) from exc
        return Response(MeSerializer(request.user).data, status=status.HTTP_200_OK)
