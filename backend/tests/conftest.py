import pytest
from pytest_django import Settings
from rest_framework.test import APIClient

from users.models import CustomUser


@pytest.fixture(autouse=True)
def use_dummy_cache_backend(settings: Settings) -> None:
    settings.CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.dummy.DummyCache",
        }
    }


@pytest.fixture
def django_test_user(db: None, django_user_model: type[CustomUser]) -> CustomUser:
    """
    Creates and returns a test user instance.
    """
    user = django_user_model.objects.create_user(
        username="testuser", email="testuser@example.com", password="x5AXFqw7"
    )

    return user


@pytest.fixture
def api_client() -> APIClient:
    """
    Returns an instance of REST Framework APIClient.
    """
    return APIClient()
