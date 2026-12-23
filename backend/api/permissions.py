"""Permissions for the project."""

from rest_framework import permissions


class IsAuthorOrReadOnly(permissions.BasePermission):
    """Defining the user."""

    def has_permission(self, request, view):
        """Check permissions."""
        return (
            request.method in permissions.SAFE_METHODS
            or request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        """Check the author."""
        return (
            request.method in permissions.SAFE_METHODS
            or obj.author == request.user
        )
