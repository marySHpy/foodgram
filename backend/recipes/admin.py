"""Admin configuration for recipes app."""

from django.contrib import admin
from django.db.models import Count

from .models import (
    Favorite,
    Ingredient,
    Recipe,
    RecipeIngredient,
    ShoppingCart,
    Tag,
)


class RecipeIngredientInline(admin.TabularInline):
    """Inline for ingredients inside a recipe."""

    model = RecipeIngredient
    extra = 1
    min_num = 1


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    """Admin configuration for tags."""

    list_display = ('id', 'name', 'slug', 'color')
    search_fields = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Ingredient)
class IngredientAdmin(admin.ModelAdmin):
    """Admin configuration for ingredients."""

    list_display = ('id', 'name', 'measurement_unit')
    search_fields = ('name',)
    list_filter = ('measurement_unit',)


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    """Admin configuration for recipes."""

    list_display = (
        'id',
        'name',
        'author',
        'cooking_time',
        'favorites_count',
        'short_code',
    )
    list_filter = ('tags', 'pub_date')
    search_fields = (
        'name',
        'author__username',
        'author__email',
        'author__first_name',
        'author__last_name',
    )
    readonly_fields = ('favorites_count', 'pub_date')
    inlines = (RecipeIngredientInline,)

    def get_queryset(self, request):
        """Annotate recipes with favorites count."""
        queryset = super().get_queryset(request)
        return queryset.annotate(
            _favorites_count=Count('favorites', distinct=True),
        )

    @admin.display(description='В избранном', ordering='_favorites_count')
    def favorites_count(self, obj):
        """Return total number of favorites for the recipe."""
        if hasattr(obj, '_favorites_count'):
            return obj._favorites_count
        return obj.favorites.count()


@admin.register(RecipeIngredient)
class RecipeIngredientAdmin(admin.ModelAdmin):
    """Admin configuration for recipe ingredients."""

    list_display = ('id', 'recipe', 'ingredient', 'amount')
    search_fields = ('recipe__name', 'ingredient__name')


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    """Admin configuration for favorites."""

    list_display = ('id', 'user', 'recipe')
    search_fields = ('user__username', 'user__email', 'recipe__name')


@admin.register(ShoppingCart)
class ShoppingCartAdmin(admin.ModelAdmin):
    """Admin configuration for shopping cart."""

    list_display = ('id', 'user', 'recipe')
    search_fields = ('user__username', 'user__email', 'recipe__name')
