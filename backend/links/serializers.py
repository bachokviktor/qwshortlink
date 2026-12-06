from rest_framework import serializers

from . import models


class LinkSerializer(serializers.ModelSerializer[models.Link]):
    """
    This serializer is used to serialize link data.
    """

    class Meta:
        model = models.Link
        fields = ["id", "url", "short_code", "clicks", "created_at", "owner"]
        read_only_fields = ["short_code", "clicks", "created_at", "owner"]


class CompactLinkSerializer(serializers.ModelSerializer[models.Link]):
    """
    This is a read-only serializer, used to
    retrieve a url and its short code.
    """

    class Meta:
        model = models.Link
        fields = ["id", "url", "short_code"]
        read_only_fields = ["url", "short_code"]
