from django.db.models import Q, QuerySet
from django_filters import rest_framework as filters

from . import models


class LinkFilter(filters.FilterSet):  # type: ignore[misc]
    class Meta:
        model = models.Link
        fields = ["short_code"]


class MultiLinkFilter(filters.FilterSet):  # type: ignore[misc]
    q = filters.CharFilter(method="url_or_code_match", label="Search")

    class Meta:
        model = models.Link
        fields = ["q"]

    def url_or_code_match(
        self, queryset: QuerySet[models.Link], name: str, value: str
    ) -> QuerySet[models.Link]:
        return queryset.filter(Q(url__icontains=value) | Q(short_code__icontains=value))
