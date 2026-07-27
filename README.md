# Personal Expense Tracker

## Project overview
Personal Expense Tracker is a Flask-based web application to record expenses and visualize spending trends. Users can add purchases (optionally with receipt photos), view recent entries, and explore monthly and all-time analytics via Chart.js.

## Technology stack
- **Backend:** Python, Flask
- **Database:** SQLite (file-based)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Jinja2 templates
- **Charts:** Chart.js (CDN)
- **Images:** receipt images stored as BLOBs; served as Base64 strings in JSON responses

## Prerequisites
- Python 3.x
- pip

## Installation and setup
```bash
cd src
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

## Build and run instructions
This project does not require a separate build step.

Run the server:
```bash
cd src
python app.py
```

Open: http://127.0.0.1:5000

## Project structure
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

## Configuration
- `EXPENSE_TRACKER_DB` (optional): Path to SQLite DB file (default: `budget.db`)
- `PORT` (optional): Server port (default: `5000`)

## Usage
- Use the UI to add purchases with date, business, amount, category, description, and optional receipt photo.
- Navigate to recent purchases and monthly overview pages to inspect spending.

## Documentation
Confluence pages:
- Documentation hub: https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/18513929/Personal+Expense+Tracker+-+Documentation
- FRD: https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/19038209/FRD+-+Personal+Expense+Tracker
- Architecture: https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/19070977/Architecture+-+Personal+Expense+Tracker
- Design (HLD & LLD): https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/19103745/Design+HLD+LLD+-+Personal+Expense+Tracker
- Wireframes: https://epam-team-hjbw82e3.atlassian.net/wiki/spaces/~71202032a8c2ce98634c7eb966e4019e7b3bea/pages/18219028/Wireframes+-+Personal+Expense+Tracker

## Version control
This workspace is not currently detected as a Git repository, so commits/branch info cannot be recorded from here.