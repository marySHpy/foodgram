"""Pagination for the project."""

from rest_framework.pagination import PageNumberPagination


class CustomPageNumberPagination(PageNumberPagination):
    """Pagination itself."""

    page_size_query_param = 'limit'
    page_size = 6
