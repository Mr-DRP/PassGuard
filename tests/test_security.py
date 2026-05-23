import pytest


@pytest.mark.django_db
def test_dashboard_blocks_anonymous(client):
    """Unauthenticated user should be redirected to login."""
    response = client.get("/accounts/dashboard/")
    assert response.status_code == 302
    assert "login" in response.url


@pytest.mark.django_db
def test_admin_blocks_regular_user(client, regular_user):
    """Regular user accessing admin-only areas should get 302 or 403."""
    client.force_login(regular_user)
    response = client.get("/admin/")
    assert response.status_code in [302, 403]


@pytest.mark.django_db
def test_analyser_requires_login(client):
    """Checker page should redirect if not logged in."""
    response = client.get("/analyser/checker/")
    assert response.status_code == 302
    assert "login" in response.url
