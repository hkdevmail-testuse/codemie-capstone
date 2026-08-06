import base64
import os
import sqlite3
from datetime import datetime
from typing import Optional

from flask import Flask, jsonify, render_template, request, current_app, g

from db.init_db import init_db


def create_app() -> Flask:
    app = Flask(__name__)

    # Configuration
    app.config["DATABASE"] = os.environ.get("EXPENSE_TRACKER_DB", "budget.db")
    app.config["MAX_CONTENT_LENGTH"] = 6 * 1024 * 1024  # 6MB uploads

    # Auto-initialize database based on schema
    init_db(app.config["DATABASE"])

    # Database connection via g for thread safety
    def get_db_connection() -> sqlite3.Connection:
        if 'db_conn' not in g:
            db_conn = sqlite3.connect(app.config["DATABASE"])
            db_conn.row_factory = sqlite3.Row
            g.db_conn = db_conn
        return g.db_conn

    @app.teardown_appcontext
    def close_db_connection(exc):
        db_conn = g.pop('db_conn', None)
        if db_conn is not None:
            db_conn.close()

    # Helper: Validate ISO date (YYYY-MM-DD)
    def parse_iso_date(date_str: str) -> str:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except Exception:
            raise ValueError("Date must be YYYY-MM-DD")

    # Helper: Safe sort order
    def safe_sort(sort_value: Optional[str] = None) -> str:
        return "ASC" if (sort_value or "").strip().upper() == "ASC" else "DESC"

    # Views: HTML pages
    @app.route("/")
    def home():
        return render_template("index.html")

    @app.route("/add")
    def add_page():
        return render_template("add.html")

    @app.route("/recent")
    def recent_page():
        return render_template("recent.html")

    @app.route("/monthly")
    def monthly_page():
        return render_template("monthly.html")

    # ------------------ API ROUTES ------------------

    @app.route("/add", methods=["POST"])
    def add_purchase():
        form = request.form
        files = request.files
        date = (form.get("date") or "").strip()
        business = (form.get("business") or "").strip()
        amount_raw = (form.get("amount") or "").strip()
        category = (form.get("category") or "").strip()
        description = (form.get("description") or "").strip() or None
        photo_file = files.get("photo")

        # Validate required fields
        if not date or not business or not amount_raw or not category:
            return jsonify({"success": False, "error": "Missing required fields"}), 400

        # Validate date format
        try:
            date = parse_iso_date(date)
        except ValueError:
            return jsonify({"success": False, "error": "Invalid date format"}), 400

        # Validate and parse amount
        try:
            amount = float(amount_raw)
            if amount < 0:
                raise ValueError
        except ValueError:
            return jsonify({"success": False, "error": "Invalid amount"}), 400

        # Optional: Validate category (if you wish to restrict choices, add here)

        # Photo as BLOB, optional
        photo_blob = None
        if photo_file and photo_file.filename:
            photo_blob = photo_file.read()
            if not photo_blob:
                photo_blob = None

        # Save to database
        try:
            db = get_db_connection()
            db.execute(
                """
                INSERT INTO purchases (date, business, amount, category, description, photo)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (date, business, amount, category, description, photo_blob),
            )
            db.commit()
            return jsonify({"success": True})
        except sqlite3.Error as e:
            current_app.logger.exception("DB error on add_purchase")
            return jsonify({"success": False, "error": "Database error"}), 500

    @app.route("/month-data", methods=["GET"])
    def get_month_data():
        """
        Returns a list of purchases for a month,
        accepts optional 'month' (YYYY-MM), and 'limit' (max 500)
        """
        limit_raw = request.args.get("limit", "50")
        month = (request.args.get("month") or "").strip() or None

        try:
            limit = min(max(int(limit_raw), 1), 500)
        except ValueError:
            limit = 50

        db = get_db_connection()
        try:
            if month:
                # Validate month YYYY-MM
                try:
                    datetime.strptime(month, "%Y-%m")
                except Exception:
                    return jsonify({"error": "Invalid month format"}), 400
                rows = db.execute(
                    """
                    SELECT id, date, business, amount, category, description, photo
                    FROM purchases
                    WHERE strftime('%Y-%m', date) = ?
                    ORDER BY date DESC, id DESC
                    LIMIT ?
                    """,
                    (month, limit),
                ).fetchall()
            else:
                rows = db.execute(
                    """
                    SELECT id, date, business, amount, category, description, photo
                    FROM purchases
                    ORDER BY date DESC, id DESC
                    LIMIT ?
                    """,
                    (limit,),
                ).fetchall()

            purchases = []
            for row in rows:
                photo_b64 = base64.b64encode(row["photo"]).decode("utf-8") if row["photo"] else None
                purchases.append(
                    {
                        "id": row["id"],
                        "date": row["date"],
                        "business": row["business"],
                        "amount": float(row["amount"]),
                        "category": row["category"],
                        "description": row["description"] or "",
                        "photo": photo_b64,
                    }
                )
            return jsonify(purchases)
        except sqlite3.Error as e:
            current_app.logger.exception("DB error on get_month_data")
            return jsonify({"error": "Database error"}), 500

    @app.route("/overview-data", methods=["GET"])
    def get_overview_data():
        """
        Returns monthly totals for all months.
        Accepts optional 'sort' (ASC | DESC, default DESC)
        """
        sort_order = safe_sort(request.args.get("sort"))
        db = get_db_connection()
        try:
            rows = db.execute(
                f"""
                SELECT strftime('%Y-%m', date) AS month, SUM(amount) AS total_amount
                FROM purchases
                GROUP BY month
                ORDER BY month {sort_order}
                """
            ).fetchall()
            data = [
                {
                    "month": row["month"],
                    "total": float(row["total_amount"] or 0),
                }
                for row in rows
            ]
            return jsonify(data)
        except sqlite3.Error as e:
            current_app.logger.exception("DB error on get_overview_data")
            return jsonify({"error": "Database error"}), 500

    @app.route("/monthly-category-data", methods=["GET"])
    def get_monthly_category_data():
        """
        Returns a category breakdown for a given month, or for all time if month not provided.
        Accepts optional 'month' (YYYY-MM)
        """
        month = (request.args.get("month") or "").strip() or None
        db = get_db_connection()
        try:
            if month:
                try:
                    datetime.strptime(month, "%Y-%m")
                except Exception:
                    return jsonify({"error": "Invalid month format"}), 400
                rows = db.execute(
                    """
                    SELECT category, SUM(amount) AS category_amount
                    FROM purchases
                    WHERE strftime('%Y-%m', date) = ?
                    GROUP BY category
                    ORDER BY category_amount DESC
                    """,
                    (month,),
                ).fetchall()
            else:
                rows = db.execute(
                    """
                    SELECT category, SUM(amount) AS category_amount
                    FROM purchases
                    GROUP BY category
                    ORDER BY category_amount DESC
                    """
                ).fetchall()

            data = [
                {
                    "category": row["category"],
                    "category_amount": float(row["category_amount"] or 0),
                }
                for row in rows
            ]
            return jsonify(data)
        except sqlite3.Error as e:
            current_app.logger.exception("DB error on get_monthly_category_data")
            return jsonify({"error": "Database error"}), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
