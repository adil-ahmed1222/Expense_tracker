"""
SQLite database layer for AI Expense Tracker.
Handles connection, schema initialization, and CRUD operations.
"""

import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "expense_tracker.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    description TEXT,
    date TEXT NOT NULL
);
"""


def ensure_database_dir() -> None:
    """Create database directory if it does not exist."""
    DB_DIR.mkdir(parents=True, exist_ok=True)


@contextmanager
def get_connection():
    """Context manager for SQLite connections with row factory."""
    ensure_database_dir()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    """Initialize database and transactions table."""
    ensure_database_dir()
    with get_connection() as conn:
        conn.execute(CREATE_TABLE_SQL)


def add_transaction(
    tx_type: str,
    amount: float,
    category: str,
    description: str,
    date: str,
) -> int:
    """Insert a new transaction. Returns the new row id."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO transactions (type, amount, category, description, date)
            VALUES (?, ?, ?, ?, ?)
            """,
            (tx_type.strip(), float(amount), category.strip(), description.strip(), date),
        )
        return cursor.lastrowid


def get_transaction(tx_id: int) -> Optional[dict[str, Any]]:
    """Fetch a single transaction by id."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM transactions WHERE id = ?", (tx_id,)
        ).fetchone()
        return dict(row) if row else None


def get_all_transactions(
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    category: Optional[str] = None,
    tx_type: Optional[str] = None,
) -> list[dict[str, Any]]:
    """Fetch transactions with optional filters."""
    query = "SELECT * FROM transactions WHERE 1=1"
    params: list[Any] = []

    if date_from:
        query += " AND date >= ?"
        params.append(date_from)
    if date_to:
        query += " AND date <= ?"
        params.append(date_to)
    if category and category != "All":
        query += " AND category = ?"
        params.append(category)
    if tx_type and tx_type != "All":
        query += " AND type = ?"
        params.append(tx_type)

    query += " ORDER BY date DESC, id DESC"

    with get_connection() as conn:
        rows = conn.execute(query, params).fetchall()
        return [dict(row) for row in rows]


def update_transaction(
    tx_id: int,
    tx_type: str,
    amount: float,
    category: str,
    description: str,
    date: str,
) -> bool:
    """Update an existing transaction. Returns True if a row was updated."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE transactions
            SET type = ?, amount = ?, category = ?, description = ?, date = ?
            WHERE id = ?
            """,
            (tx_type, float(amount), category, description, date, tx_id),
        )
        return cursor.rowcount > 0


def delete_transaction(tx_id: int) -> bool:
    """Delete a transaction by id."""
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM transactions WHERE id = ?", (tx_id,))
        return cursor.rowcount > 0


def get_summary(
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
) -> dict[str, float]:
    """Calculate total income, expense, and balance."""
    transactions = get_all_transactions(date_from=date_from, date_to=date_to)
    income = sum(t["amount"] for t in transactions if t["type"].lower() == "income")
    expense = sum(t["amount"] for t in transactions if t["type"].lower() == "expense")
    return {
        "income": income,
        "expense": expense,
        "balance": income - expense,
    }


def get_categories() -> list[str]:
    """Return distinct categories from the database."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT DISTINCT category FROM transactions ORDER BY category"
        ).fetchall()
        return [row["category"] for row in rows]


def seed_sample_data() -> None:
    """Insert sample transactions if the table is empty (for first-run demo)."""
    with get_connection() as conn:
        count = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
        if count > 0:
            return

    samples = [
        ("Income", 50000, "Salary", "Monthly salary", "2026-05-01"),
        ("Expense", 3500, "Food", "Groceries", "2026-05-02"),
        ("Expense", 2500, "Transport", "Fuel", "2026-05-03"),
        ("Expense", 8000, "Shopping", "Electronics", "2026-05-05"),
        ("Expense", 4200, "Bills", "Electricity", "2026-05-08"),
        ("Income", 5000, "Freelance", "Side project", "2026-05-10"),
        ("Expense", 1800, "Entertainment", "Movie night", "2026-05-12"),
    ]
    for tx_type, amount, category, description, date in samples:
        add_transaction(tx_type, amount, category, description, date)
