import requests


def test_auth_valid_credentials_returns_token(base_url):
    r = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=30,
    )
    assert r.status_code == 200
    assert "token" in r.json()


def test_auth_invalid_credentials_returns_reason(base_url):
    """Negative case: bad credentials return a 'Bad credentials' reason, not a token."""
    r = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "wrong"},
        timeout=30,
    )
    assert r.status_code == 200
    assert r.json().get("reason") == "Bad credentials"
