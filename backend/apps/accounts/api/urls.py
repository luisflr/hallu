from django.urls import path

from .views import AcceptTermsView, CurrentTermsView, MeView

urlpatterns = [
    path("me/", MeView.as_view(), name="me"),
    path("me/terms/accept/", AcceptTermsView.as_view(), name="accept-terms"),
    path("terms/current/", CurrentTermsView.as_view(), name="current-terms"),
]
