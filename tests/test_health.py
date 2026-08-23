import requests


def test_ping_returns_201(base_url):
    """Health check: the service should respond to /ping with 201 Created."""
    r = requests.get(f"{base_url}/ping", timeout=30)
    assert r.status_code == 201
