# Playwright-Python Test Suite (Expense Tracker)

## Prerequisites
- Python 3.10+
- The Flask app running locally

## Install
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r tests/playwright/requirements.txt
playwright install --with-deps
```

## Run tests
Set base URL (optional):
```bash
export BASE_URL=http://127.0.0.1:5000
```

Run:
```bash
pytest -q --html=reports/report.html --self-contained-html
```

## Notes
- Tests use API calls to seed data for UI validations (no direct DB access).
- Do not run against production.
