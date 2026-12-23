"""Custome field to decode a picture into a file."""

import base64
import uuid

from django.core.files.base import ContentFile
from rest_framework import serializers


class Base64ImageField(serializers.ImageField):
    """A DRF field to decode pictures."""

    def to_internal_value(self, data):
        """Decode a picture."""
        if isinstance(data, str) and data.startswith('data:image'):
            format_part, imgstr = data.split(';base64,')
            ext = format_part.split('/')[-1]
            file_name = f'{uuid.uuid4()}.{ext}'
            data = ContentFile(base64.b64decode(imgstr), name=file_name)
        return super().to_internal_value(data)
