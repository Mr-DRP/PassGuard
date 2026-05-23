import pytest
from accounts.models import CustomUser


@pytest.fixture
def regular_user(db):
    user = CustomUser.objects.create_user(
        username="testuser",
        password="TestPass123!",
        email="test@test.com",
        role="user",
    )
    user.is_2fa_verified = True
    user.save()
    return user


@pytest.fixture
def admin_user(db):
    user = CustomUser.objects.create_user(
        username="adminuser",
        password="AdminPass123!",
        email="admin@test.com",
        role="admin",
    )
    user.is_2fa_verified = True
    user.save()
    return user
