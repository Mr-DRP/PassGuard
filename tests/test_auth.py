import pytest
from accounts.models import CustomUser


@pytest.mark.django_db
def test_password_is_hashed():
    """OWASP A02: Password stored as bcrypt hash, never plain text."""
    user = CustomUser.objects.create_user(username="hashtest", password="MySecret123!")
    assert user.password != "MySecret123!"
    assert user.password.startswith("bcrypt")


@pytest.mark.django_db
def test_login_redirects_to_2fa(client):
    """OWASP A07: Login does not go straight to dashboard."""
    CustomUser.objects.create_user(username="user2fa", password="Pass123!")
    response = client.post("/accounts/login/", {"username": "user2fa", "password": "Pass123!"})
    assert response.status_code == 302
    assert "verify-2fa" in response.url


@pytest.mark.django_db
def test_wrong_password_rejected(client):
    """Invalid credentials should not authenticate."""
    CustomUser.objects.create_user(username="wrongpw", password="Correct123!")
    response = client.post("/accounts/login/", {"username": "wrongpw", "password": "Wrong!"})
    assert response.status_code == 200  # Stays on login page
