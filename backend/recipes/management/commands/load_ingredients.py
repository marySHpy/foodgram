"""Load ingredients from a data/json file."""

import json
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from recipes.models import Ingredient


class Command(BaseCommand):
    """Make a command."""

    help = (
        'Загружает ингредиенты из файла data/ingredients.json в базу данных.'
    )

    def handle(self, *args, **options):
        """Download ingredients from a json file."""
        data_path = (
            Path(settings.BASE_DIR).parent / 'data' / 'ingredients.json'
        )
        if not data_path.exists():
            self.stderr.write(self.style.ERROR(f'Файл не найден: {data_path}'))
            return

        with open(data_path, encoding='utf-8') as file:
            data = json.load(file)

        ingredients = [
            Ingredient(
                name=item['name'],
                measurement_unit=item['measurement_unit'],
            )
            for item in data
        ]
        Ingredient.objects.bulk_create(ingredients, ignore_conflicts=True)
        self.stdout.write(
            self.style.SUCCESS(
                f'Успешно загружено ингредиентов: {len(ingredients)}'
            )
        )
