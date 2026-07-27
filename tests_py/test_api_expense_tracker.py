import pytest
import requests


@pytest.mark.api
def test_add_purchase_api_validates_missing_required_fields(app_config) -> None:
    r = requests.post(
        f"{app_config.base_url}/add",
        data={"date": "2026-07-03", "business": "", "amount": "10.00", "category": "Misc"},
        timeout=10,
    )
    assert r.status_code == 400
    assert "Missing required fields" in r.text


@pytest.mark.api
def test_add_purchase_api_validates_invalid_date_format(app_config) -> None:
    r = requests.post(
        f"{app_config.base_url}/add",
        data={"date": "07/03/2026", "business": "Store", "amount": "10.00", "category": "Misc"},
        timeout=10,
    )
    assert r.status_code == 400
    assert "Invalid date format" in r.text


@pytest.mark.api
def test_add_purchase_api_validates_invalid_amount_negative(app_config) -> None:
    r = requests.post(
        f"{app_config.base_url}/add",
        data={"date": "2026-07-03", "business": "Store", "amount": "-1", "category": "Misc"},
        timeout=10,
    )
    assert r.status_code == 400
    assert "Invalid amount" in r.text


@pytest.mark.api
def test_month_data_returns_purchases_with_enforced_limit(app_config) -> None:
    r = requests.get(f"{app_config.base_url}/month-data?limit=1", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) <= 1


@pytest.mark.api
def test_month_data_filters_by_month(app_config) -> None:
    # Ensure at least one purchase in month
    requests.post(
        f"{app_config.base_url}/add",
        data={"date": "2026-07-10", "business": "MonthSeed", "amount": "1.00", "category": "Misc"},
        timeout=10,
    )

    r = requests.get(f"{app_config.base_url}/month-data?month=2026-07&limit=50", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    for item in data:
        assert item["date"].startswith("2026-07")


@pytest.mark.api
def test_overview_data_returns_monthly_totals_sorted_ascending(app_config) -> None:
    r = requests.get(f"{app_config.base_url}/overview-data?sort=ASC", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    months = [d["month"] for d in data]
    assert months == sorted(months)


@pytest.mark.api
def test_monthly_category_data_can_be_fetched_for_specific_month(app_config) -> None:
    # Ensure at least one purchase in month
    requests.post(
        f"{app_config.base_url}/add",
        data={"date": "2026-07-11", "business": "CatSeed", "amount": "2.00", "category": "Groceries"},
        timeout=10,
    )

    r = requests.get(f"{app_config.base_url}/monthly-category-data?month=2026-07", timeout=10)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
