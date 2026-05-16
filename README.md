# AI Expense Tracker

A modern, full-stack expense tracking web application built with **Python**, **Streamlit**, and **SQLite**. Track income and expenses, visualize spending with interactive charts, and export your data — all from a polished dark-themed dashboard.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)
![SQLite](https://img.shields.io/badge/SQLite-3-green)

## Features

| Feature | Description |
|---------|-------------|
| **Dashboard** | Total income, expense, balance, recent transactions, pie & bar charts |
| **Add Transaction** | Create income/expense with category, description, and date |
| **CRUD** | Update and delete existing transactions |
| **Analytics** | Pie charts, bar charts, monthly analysis, expense trends |
| **Filters** | Date range and category filters on all views |
| **Export** | Export filtered data to CSV (download or save to `exports/`) |
| **Database** | SQLite with automatic table creation |
| **UI** | Modern dark theme, sidebar navigation, emoji icons, Plotly charts |

## Project Structure

```
AI_Expense_Tracker/
├── app.py                 # Main Streamlit entry point
├── database.py            # SQLite CRUD & schema
├── requirements.txt
├── README.md
├── .gitignore
├── setup.ps1 / setup.sh   # Automated environment setup
├── run.ps1                # Quick run (Windows)
├── github_push.ps1        # GitHub push automation
├── pages/
│   ├── dashboard.py
│   ├── add_transaction.py
│   ├── analytics.py
│   └── export_data.py
├── utils/
│   ├── charts.py
│   ├── helpers.py
│   └── styles.py
├── database/
│   └── expense_tracker.db   # Auto-created on first run
├── assets/
│   └── logo.png
└── exports/
    └── transactions.csv     # Generated on export
```

## Technologies Used

- **Frontend:** Streamlit
- **Backend:** Python
- **Database:** SQLite (`sqlite3`)
- **Data:** pandas
- **Charts:** Plotly

## Installation

### Prerequisites

- Python 3.9 or higher
- pip
- Git (optional, for GitHub push)

### Option A — Automated setup (Windows)

```powershell
cd AI_Expense_Tracker
.\setup.ps1
```

### Option B — Automated setup (Mac/Linux)

```bash
cd AI_Expense_Tracker
chmod +x setup.sh
./setup.sh
```

### Option C — Manual setup

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Generate logo (optional)
python scripts/create_logo.py
```

## Running the Application

```bash
# Activate venv first, then:
streamlit run app.py
```

**Windows quick run:**

```powershell
.\run.ps1
```

The app opens at **http://localhost:8501**

## Usage Flow

1. Open the **Dashboard** to see totals and charts (sample data loads on first run).
2. Go to **Add Transaction** to record income or expenses.
3. Use **Analytics** for detailed charts and monthly breakdowns.
4. **Export Data** to download or save a CSV file.

## Database Schema

**Table:** `transactions`

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (auto-increment) |
| type | TEXT | `Income` or `Expense` |
| amount | REAL | Transaction amount |
| category | TEXT | Category name |
| description | TEXT | Optional notes |
| date | TEXT | ISO date `YYYY-MM-DD` |

## Screenshots

> Add screenshots here after running the app:
>
> - `screenshots/dashboard.png`
> - `screenshots/analytics.png`
> - `screenshots/add_transaction.png`

## GitHub Push Automation

Replace `YOUR_GITHUB_REPO_LINK` with your repository URL.

**Manual commands:**

```bash
git init
git add .
git commit -m "Initial Expense Tracker Commit"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_LINK
git push -u origin main
```

**Windows script:**

```powershell
.\github_push.ps1 -RepoUrl "https://github.com/username/AI_Expense_Tracker.git"
```

## Terminal Commands Reference

| Action | Command |
|--------|---------|
| Create venv | `python -m venv venv` |
| Activate (Windows) | `venv\Scripts\activate` |
| Activate (Mac/Linux) | `source venv/bin/activate` |
| Install deps | `pip install -r requirements.txt` |
| Run app | `streamlit run app.py` |

## License

This project is open source and available for personal and educational use.

---

**AI Expense Tracker** — Track smarter. Spend wiser.
