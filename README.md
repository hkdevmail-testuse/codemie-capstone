# Personal Expense Tracker

## Overview

Personal Expense Tracker is a Flask-based web application that helps you record daily expenses, categorize spending, and visualize trends with insightful analytics. Users can add expenditures, optionally attach receipt photos, review recent transactions, and analyze their finances with dynamic charts (via Chart.js).

## Features

- Add expenses with date, business, amount, category, description, and optional receipt/photo upload.
- Browse recent purchases and monthly overviews.
- View analytics with monthly and all-time expense distribution and trends.
- Charts powered by Chart.js for clear visualization.
- Receipt images stored efficiently and displayed inline.
- Simple, user-friendly UI built with HTML5, CSS3, and JavaScript.

## Technology Stack

- **Backend:** Python, Flask (WSGI server)
- **Database:** SQLite (file-based), managed via schema and automatic initialization scripts
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, [Jinja2 templates](https://jinja.palletsprojects.com/)
- **Charts:** [Chart.js](https://www.chartjs.org/) (via CDN)
- **Images:** Receipt images saved as BLOBs, served as Base64 for integration in frontend

---

## Prerequisites

- **Python 3.7+**
- **pip** (Python package installer)

---

## Installation and Backend Setup

1. **Clone or download the repository** and navigate to the `src/` directory:

   ```bash
   cd src
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On Unix/Mac:
   source .venv/bin/activate
   ```

3. **Install required dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database schema and sample data (if running for the first time):**

    By default, the app will initialize the database (`budget.db`) automatically on first run using the schema below. If you need to manually (re-)initialize, use:

   ```bash
   python db/init_db.py
   ```

---

## Database Schema

The primary table for purchases/expenses is defined in `db/schema.sql` as follows:

```sql
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,
    business TEXT,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    receipt BLOB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
- **id:** Unique identifier for the expense (auto-incremented)
- **date:** ISO date string (YYYY-MM-DD)
- **business:** Name or description of vendor/store
- **amount:** Expense amount (float)
- **category:** User-defined or fixed set of categories (e.g., Food, Transport, etc.)
- **description:** Optional free-text notes
- **receipt:** Optional image/photo binary data (JPEG/PNG, stored as BLOB)
- **created_at:** Timestamp the entry was added

---

## Configuration

You can configure some environment variables for deployment/customization:

- `EXPENSE_TRACKER_DB`: Path to the SQLite DB file (default: `budget.db` in src/)
- `PORT`: Server port to listen on (default: `5000`)

Set in your shell before running:

```bash
export EXPENSE_TRACKER_DB=your/custom/path/mydb.sqlite
export PORT=8080
```

---

## Running the App

1. **Start the server from the `src/` directory:**

   ```bash
   python app.py
   ```

   The server will start (by default) at: [http://127.0.0.1:5000](http://127.0.0.1:5000)

2. **Access the app in your browser** for adding, viewing, and analyzing your expenses.

---

## Testing

- **Manual Testing:** Use the web UI to add purchases, receipts, and verify analytics and recent entries pages.
- **Unit Testing:** If you add tests (not in default setup), run them with `pytest` or your preferred runner:
  ```bash
  pytest
  ```
- **Database Reset:** To clear and re-initialize the DB, run:
  ```bash
  python db/init_db.py
  ```

---

## Project Structure

```text
.
├── README.md
├── docs/
│   └── codemie/...
└── src/
    ├── app.py
    ├── requirements.txt
    ├── db/
    │   ├── init_db.py
    │   └── schema.sql
    ├── static/
    │   ├── images/
    │   ├── script.js
    │   └── styles.css
    └── templates/
        ├── index.html
        ├── add.html
        ├── recent.html
        └── monthly.html
```

---

## Documentation

- [Documentation hub](https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/18513929/Personal+Expense+Tracker+-+Documentation)
- [Functional Requirements Document (FRD)](https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/19038209/FRD+-+Personal+Expense+Tracker)
- [Architecture](https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/19070977/Architecture+-+Personal+Expense+Tracker)
- [Design (HLD & LLD)](https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/19103745/Design+HLD+LLD+-+Personal+Expense+Tracker)
- [Wireframes](https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/18219028/Wireframes+-+Personal+Expense+Tracker)

---

## Version Control

> This workspace is not currently detected as a Git repository, so commits/branch info cannot be recorded from here.