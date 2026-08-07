import pytest


@pytest.mark.api
@pytest.mark.data
def test_overview_data_returns_json_array(api_client):
    r = api_client.get("/overview-data", timeout=10)
    assert r.status_code == 200
    payload = r.json()
    assert isinstance(payload, list)


@pytest.mark.api
@pytest.mark.data
def test_month_data_supports_month_and_limit(api_client):
    r = api_client.get("/month-data?month=2026-08&limit=10", timeout=10)
    assert r.status_code == 200
    payload = r.json()
    assert isinstance(payload, list)
    assert len(payload) <= 10
