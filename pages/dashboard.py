"""
Dashboard page: summary metrics, charts, and recent transactions.
"""

import streamlit as st

import database as db
from utils.charts import category_pie_chart, monthly_bar_chart
from utils.helpers import format_currency, transactions_to_dataframe
from utils.styles import page_header


def render() -> None:
    """Render the dashboard view."""
    page_header(
        "Dashboard",
        "Overview of your income, expenses, and recent activity",
        "📊",
    )

    # Filters
    all_time = st.checkbox("📅 All time", value=True, key="dash_all_time")
    col1, col2, col3 = st.columns(3)
    date_from_str, date_to_str = None, None
    if not all_time:
        from datetime import date

        with col1:
            date_from = st.date_input("From date", value=date.today().replace(day=1), key="dash_date_from")
            date_from_str = date_from.isoformat()
        with col2:
            date_to = st.date_input("To date", value=date.today(), key="dash_date_to")
            date_to_str = date_to.isoformat()
    with col3:
        categories = ["All"] + db.get_categories()
        category_filter = st.selectbox("Category", categories, key="dash_category")

    transactions = db.get_all_transactions(
        date_from=date_from_str,
        date_to=date_to_str,
        category=category_filter,
    )
    summary = db.get_summary(date_from=date_from_str, date_to=date_to_str)

    # Apply category filter to summary manually if needed (get_summary doesn't filter category)
    if category_filter != "All":
        transactions_for_summary = [
            t for t in transactions if t["category"] == category_filter
        ]
        income = sum(
            t["amount"] for t in transactions_for_summary if t["type"].lower() == "income"
        )
        expense = sum(
            t["amount"] for t in transactions_for_summary if t["type"].lower() == "expense"
        )
        summary = {"income": income, "expense": expense, "balance": income - expense}

    # Metric cards
    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("💰 Total Income", format_currency(summary["income"]))
    with m2:
        st.metric("💸 Total Expense", format_currency(summary["expense"]))
    with m3:
        balance_delta = "positive" if summary["balance"] >= 0 else "negative"
        st.metric(
            "🏦 Balance",
            format_currency(summary["balance"]),
            delta=balance_delta,
            delta_color="normal" if summary["balance"] >= 0 else "inverse",
        )

    st.divider()

    # Charts
    df = transactions_to_dataframe(transactions)
    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.plotly_chart(
            category_pie_chart(df, "Expense"),
            use_container_width=True,
            key="dash_pie",
        )
    with chart_col2:
        st.plotly_chart(
            monthly_bar_chart(df),
            use_container_width=True,
            key="dash_bar",
        )

    st.divider()

    # Recent transactions table
    st.subheader("📋 Recent Transactions")
    if transactions:
        display_df = transactions_to_dataframe(transactions[:15])
        display_df["amount"] = display_df["amount"].apply(
            lambda x: format_currency(float(x))
        )
        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "id": st.column_config.NumberColumn("ID", width="small"),
                "type": st.column_config.TextColumn("Type"),
                "amount": st.column_config.TextColumn("Amount"),
                "category": st.column_config.TextColumn("Category"),
                "description": st.column_config.TextColumn("Description"),
                "date": st.column_config.TextColumn("Date"),
            },
        )
    else:
        st.info("No transactions yet. Add your first transaction from the sidebar!")
