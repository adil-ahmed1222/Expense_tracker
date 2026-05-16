"""
Helper utilities: paths, formatting, categories, and folder setup.
"""

from datetime import date, datetime
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
EXPORTS_DIR = BASE_DIR / "exports"
ASSETS_DIR = BASE_DIR / "assets"
LOGO_PATH = ASSETS_DIR / "logo.png"
EXPORT_CSV_PATH = EXPORTS_DIR / "transactions.csv"

INCOME_CATEGORIES = [
    "Salary",
    "Freelance",
    "Investment",
    "Business",
    "Gift",
    "Other Income",
]

EXPENSE_CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Healthcare",
    "Education",
    "Rent",
    "Other Expense",
]

ALL_CATEGORIES = sorted(set(INCOME_CATEGORIES + EXPENSE_CATEGORIES))


def ensure_project_folders() -> None:
    """Create required project directories automatically."""
    for folder in (
        BASE_DIR / "database",
        EXPORTS_DIR,
        ASSETS_DIR,
        BASE_DIR / "pages",
        BASE_DIR / "utils",
    ):
        folder.mkdir(parents=True, exist_ok=True)

    if not LOGO_PATH.exists():
        try:
            from scripts.create_logo import create_logo

            create_logo()
        except Exception:
            pass  # Logo is optional; app shows text branding if missing


def format_currency(amount: float, symbol: str = "₹") -> str:
    """Format amount as Indian Rupee currency string."""
    return f"{symbol}{amount:,.2f}"


def parse_date(value) -> str:
    """Convert date input to ISO string YYYY-MM-DD."""
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, datetime):
        return value.date().isoformat()
    return str(value)


def transactions_to_dataframe(transactions: list[dict]) -> pd.DataFrame:
    """Convert transaction list to a pandas DataFrame."""
    if not transactions:
        return pd.DataFrame(
            columns=["id", "type", "amount", "category", "description", "date"]
        )
    df = pd.DataFrame(transactions)
    column_order = ["id", "type", "amount", "category", "description", "date"]
    return df[[c for c in column_order if c in df.columns]]


def export_to_csv(transactions: list[dict], path: Path | None = None) -> Path:
    """Export transactions to CSV and return the file path."""
    ensure_project_folders()
    output_path = path or EXPORT_CSV_PATH
    df = transactions_to_dataframe(transactions)
    df.to_csv(output_path, index=False)
    return output_path


def get_categories_for_type(tx_type: str) -> list[str]:
    """Return category list based on transaction type."""
    if tx_type.lower() == "income":
        return INCOME_CATEGORIES
    return EXPENSE_CATEGORIES
