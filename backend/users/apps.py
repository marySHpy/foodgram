"""Apps for users."""

from django.apps import AppConfig


class UsersConfig(AppConfig):
    """App for user."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'
    verbose_name = 'Пользователи'
