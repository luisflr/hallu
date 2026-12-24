import os

os.environ.setdefault("DJANGO_SECRET_KEY", "solo-para-pruebas")
os.environ.setdefault("DATABASE_URL", "postgres://hallu:hallu@localhost:5432/hallu")

from .base import *  # noqa: E402, F403

EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
ALLOWED_HOSTS = ["testserver", "localhost"]
ACCOUNT_RATE_LIMITS = False
