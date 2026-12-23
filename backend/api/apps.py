"""App file for API."""

from django.apps import AppConfig


class ApiConfig(AppConfig):
    """Main class."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'api'
    verbose_name = 'API'
