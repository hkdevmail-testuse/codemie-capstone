-- SQLite schema for Personal Expense Tracker
-- Keep this file idempotent.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS purchases (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  date TEXT NOT NULL, -- ISO-8601 (YYYY-MM-DD)
  business TEXT NOT NULL,
  amount REAL NOT NULL CHECK (amount >= 0),
  category TEXT NOT NULL,
  description TEXT,
  photo BLOB,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);

-- Ensure created_at column exists (for idempotency in migrations)
-- In SQLite, ALTER TABLE to add column only if it doesn't exist isn't supported natively.
-- Manual migrations should ensure created_at is present if upgrading older schemas.

CREATE INDEX IF NOT EXISTS idx_purchases_date ON purchases(date);
CREATE INDEX IF NOT EXISTS idx_purchases_category ON purchases(category);
CREATE INDEX IF NOT EXISTS idx_purchases_created_at ON purchases(created_at);

-- Composite indexes for common API query patterns
CREATE INDEX IF NOT EXISTS idx_purchases_date_category ON purchases(date, category);
CREATE INDEX IF NOT EXISTS idx_purchases_category_business ON purchases(category, business);
CREATE INDEX IF NOT EXISTS idx_purchases_date_amount ON purchases(date, amount);
CREATE INDEX IF NOT EXISTS idx_purchases_date_created_at ON purchases(date, created_at);

-- Idempotent schema: table and indexes only created if they do not already exist.