import os
import sqlite3
from typing import Optional


def get_default_db_path() -> str:
    """Returns the default database path."""
    return os.environ.get("EXPENSE_TRACKER_DB", "budget.db")


def get_schema_sql(schema_filename: str = "schema.sql") -> str:
    """
    Loads the schema SQL from the schema.sql file located relative to this file,
    regardless of the current working directory.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    schema_path = os.path.join(base_dir, schema_filename)
    with open(schema_path, "r", encoding="utf-8") as f:
        return f.read()


def init_db(db_path: Optional[str] = None) -> None:
    """
    Initialize the SQLite database using schema.sql.
    Ensures the containing folder exists.
    Safe to call repeatedly. Works from both script or module usage.
    """
    if db_path is None:
        db_path = get_default_db_path()
    db_dir = os.path.dirname(os.path.abspath(db_path))
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)

    schema_sql = get_schema_sql()

    with sqlite3.connect(db_path) as conn:
        conn.executescript(schema_sql)
        conn.commit()


if __name__ == "__main__":
    db_path = get_default_db_path()
    init_db(db_path)
    print(f"Initialized DB at {db_path}")
