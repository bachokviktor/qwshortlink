from rest_framework.permissions import BasePermission
from rest_framework.request import Request
from rest_framework.views import APIView

from .models import Link


class IsOwner(BasePermission):
    """
    Grants access only to the owner of the link.
    """

    def has_object_permission(self, request: Request, view: APIView, obj: Link) -> bool:
        return request.user == obj.owner
