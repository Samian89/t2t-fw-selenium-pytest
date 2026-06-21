"""API tests hitting the users backend (no browser)."""
import requests
import pytest


@pytest.mark.api
def test_list_users_returns_page_two(api_base_url):
    resp = requests.get(f"{api_base_url}/users", params={"page": 2}, timeout=15)
    assert resp.status_code == 200
    body = resp.json()
    assert body["page"] == 2
    assert len(body["data"]) > 0


@pytest.mark.api
def test_single_user_has_email(api_base_url):
    resp = requests.get(f"{api_base_url}/users/2", timeout=15)
    assert resp.status_code == 200
    data = resp.json()["data"]
    assert data["id"] == 2
    assert "@" in data["email"]


@pytest.mark.api
def test_unknown_user_returns_404(api_base_url):
    resp = requests.get(f"{api_base_url}/users/23", timeout=15)
    assert resp.status_code == 404
