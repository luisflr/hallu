from urllib.parse import urlparse

from django.conf import settings
from django.db import migrations
from django.utils import timezone


def seed(apps, schema_editor):
    """Primera versión de términos y nombre del sitio para los correos."""
    TermsVersion = apps.get_model("accounts", "TermsVersion")
    Site = apps.get_model("sites", "Site")
    base = settings.FRONTEND_URL
    TermsVersion.objects.get_or_create(
        version="1.0",
        defaults={
            "terms_url": f"{base}/terminos",
            "privacy_url": f"{base}/privacidad",
            "effective_at": timezone.now(),
        },
    )
    Site.objects.update_or_create(
        id=settings.SITE_ID,
        defaults={"domain": urlparse(base).netloc, "name": "Hallu"},
    )


class Migration(migrations.Migration):
    dependencies = [
        ("accounts", "0001_initial"),
        ("sites", "0002_alter_domain_unique"),
    ]

    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
