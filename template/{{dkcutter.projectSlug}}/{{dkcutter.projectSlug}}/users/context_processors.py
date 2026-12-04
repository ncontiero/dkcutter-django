from django.conf import settings


def allauth_settings(request):
    """Expose some settings from django-allauth in templates."""
    return {
        "ACCOUNT_SIGNUP_ENABLED": settings.ACCOUNT_SIGNUP_ENABLED,
    }
