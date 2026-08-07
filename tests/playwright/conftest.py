import os
import time
from urllib.parse import urljoin

import pytest
import requests


def _base_url() -> str:
    return os.getenv("BASE_URL", "http://127.0.0.1:5000").rstrip("/") + "/"


@pytest.fixture(scope="session")
def base_url() -> str:
    return _base_url()


@pytest.fixture(scope="session")
def http_session() -> requests.Session:
    s = requests.Session()
    yield s
    s.close()


@pytest.fixture(scope="session", autouse=True)
def wait_for_app_up(http_session: requests.Session, base_url: str) -> None:
    """Wait for the Flask app to be ready before any tests execute."""
    health_url = urljoin(base_url, "/")
    deadline = time.time() + 30
    last_err = None
    while time.time() < deadline:
        try:
            r = http_session.get(health_url, timeout=2)
            if r.status_code == 200:
                return
        except Exception as e:  # noqa: BLE001
            last_err = e
        time.sleep(0.5)

    raise RuntimeError(f"App not reachable at {health_url}. Last error: {last_err}")


@pytest.fixture()
def api_client(http_session: requests.Session, base_url: str):
    """Simple API helper."""

    class Client:
        def get(self, path: str, **kwargs):
            return http_session.get(urljoin(base_url, path.lstrip("/")), **kwargs)

        def post_multipart(self, path: str, data: dict, files: dict | None = None, **kwargs):
            return http_session.post(
                urljoin(base_url, path.lstrip("/")), data=data, files=files, **kwargs
            )

    return Client()


@pytest.fixture()
def seed_purchase(api_client):
    """Create a purchase via the public /add endpoint."""

    def _seed(
        *,
        date: str = "2026-08-01",
        business: str = "Seed Business",
        amount: str = "1.00",
        category: str = "Misc",
        description: str = "seed",
    ):
        r = api_client.post_multipart(
            "/add",
            data={
                "date": date,
                "business": business,
                "amount": amount,
                "category": category,
                "description": description,
            },
            timeout=10,
        )
        assert r.status_code == 200, r.text
        payload = r.json()
        assert payload.get("success") is True, payload
        return payload

    return _seed
