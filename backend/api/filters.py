"""Filters for foodgram."""

from django.db.models import Case, IntegerField, Value, When
from django_filters.rest_framework import FilterSet, filters

from recipes.models import Ingredient, Recipe, Tag


class IngredientFilter(FilterSet):
    """Filter for ingridients."""

    name = filters.CharFilter(method='filter_name')

    class Meta:
        """Meta class."""

        model = Ingredient
        fields = ('name',)

    def filter_name(self, queryset, name, value):
        """Search in a substring."""
        if not value:
            return queryset
        return (
            queryset.filter(name__icontains=value)
            .annotate(
                starts_with=Case(
                    When(name__istartswith=value, then=Value(0)),
                    default=Value(1),
                    output_field=IntegerField(),
                )
            )
            .order_by('starts_with', 'name')
        )


class RecipeFilter(FilterSet):
    """Filter for recipes."""

    tags = filters.ModelMultipleChoiceFilter(
        field_name='tags__slug',
        to_field_name='slug',
        queryset=Tag.objects.all(),
    )
    is_favorited = filters.BooleanFilter(method='filter_is_favorited')
    is_in_shopping_cart = filters.BooleanFilter(
        method='filter_is_in_shopping_cart'
    )

    class Meta:
        """Meta class."""

        model = Recipe
        fields = ('tags', 'author', 'is_favorited', 'is_in_shopping_cart')

    def filter_is_favorited(self, queryset, name, value):
        """Show only favorite."""
        user = self.request.user
        if value and user.is_authenticated:
            return queryset.filter(favorites__user=user)
        return queryset

    def filter_is_in_shopping_cart(self, queryset, name, value):
        """Show recipes from shopping cart."""
        user = self.request.user
        if value and user.is_authenticated:
            return queryset.filter(shopping_cart__user=user)
        return queryset
