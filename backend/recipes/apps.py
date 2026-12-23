"""Apps for recipes."""

from django.apps import AppConfig


class RecipesConfig(AppConfig):
    """Create resipes."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'recipes'
    verbose_name = 'Рецепты'
