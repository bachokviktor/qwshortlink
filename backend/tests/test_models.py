import pytest

from links.models import Link
from users.models import CustomUser


@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self, django_user_model: type[CustomUser]) -> None:
        user = django_user_model.objects.create_user(
            username="testuser", email="testuser@example.com", password="x5AXFqw7"
        )

        assert user.id == 1
        assert django_user_model.objects.count() == 1


@pytest.mark.django_db
class TestLinkModel:
    def test_create_link(self, django_test_user: CustomUser) -> None:
        link = Link.objects.create(url="https://example.com/", owner=django_test_user)

        assert link.id == 1
        assert Link.objects.count() == 1
        assert link in django_test_user.links.all()
