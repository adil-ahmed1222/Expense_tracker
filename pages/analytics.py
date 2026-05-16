"""
Analytics page: interactive charts and monthly analysis.
"""

import pandas as pd
import streamlit as st

import database as db
from utils.charts import (
    category_pie_chart,
    expense_trend_line,
    monthly_bar_chart,
    type_comparison_bar,
)
from utils.helpers import format_currency, transactions_to_dataframe
from utils.styles import page_header


def render() -> None:
    """Render analytics and insights."""
    page_header(
        "Analytics",
        "Deep dive into spending patterns and monthly trends",
        "📈",
    )

    from datetime import date

    all_time = st.checkbox("📅 All time", value=True, key="analytics_all_time")
    col1, col2, col3, col4 = st.columns(4)
    date_from_str, date_to_str = None, None
    if not all_time:
        with col1:
            date_from = st.date_input("From", value=date.today().replace(day=1), key="analytics_from")
            date_from_str = date_from.isoformat()
        with col2:
            date_to = st.date_input("To", value=date.today(), key="analytics_to")
            date_to_str = date_to.isoformat()
    with col3:
        categories = ["All"] + db.get_categories()
        category = st.selectbox("Category", categories, key="analytics_category")
    with col4:
        tx_type = st.selectbox(
            "Type",
            ["All", "Income", "Expense"],
            key="analytics_type",
        )

    transactions = db.get_all_transactions(
        date_from=date_from_str,
        date_to=date_to_str,
        category=category,
        tx_type=tx_type,
    )
    df = transactions_to_dataframe(transactions)

    if df.empty:
        st.warning("No data matches your filters. Try adjusting filters or add transactions.")
        return

    income_total = df[df["type"].str.lower() == "income"]["amount"].sum()
    expense_total = df[df["type"].str.lower() == "expense"]["amount"].sum()
    tx_count = len(df)

    s1, s2, s3, s4 = st.columns(4)
    s1.metric("Transactions", tx_count)
    s2.metric("Income", format_currency(income_total))
    s3.metric("Expense", format_currency(expense_total))
    s4.metric("Net", format_currency(income_total - expense_total))

    st.divider()

    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(
            category_pie_chart(df, "Expense"),
            use_container_width=True,
            key="analytics_expense_pie",
        )
    with c2:
        st.plotly_chart(
            category_pie_chart(df, "Income"),
            use_container_width=True,
            key="analytics_income_pie",
        )

    c3, c4 = st.columns(2)
    with c3:
        st.plotly_chart(
            monthly_bar_chart(df),
            use_container_width=True,
            key="analytics_monthly",
        )
    with c4:
        st.plotly_chart(
            type_comparison_bar(df),
            use_container_width=True,
            key="analytics_compare",
        )

    st.divider()

    st.subheader("📅 Monthly Analysis")
    work = df.copy()
    work["date"] = pd.to_datetime(work["date"])
    work["month"] = work["date"].dt.to_period("M").astype(str)

    monthly_raw = (
        work.groupby(["month", "type"], as_index=False)["amount"]
        .sum()
        .pivot(index="month", columns="type", values="amount")
        .fillna(0)
        .reset_index()
    )
    for col in ["Income", "Expense"]:
        if col not in monthly_raw.columns:
            monthly_raw[col] = 0.0
    monthly_raw["Net"] = monthly_raw["Income"] - monthly_raw["Expense"]

    display_monthly = monthly_raw.copy()
    display_monthly["Income"] = display_monthly["Income"].apply(format_currency)
    display_monthly["Expense"] = display_monthly["Expense"].apply(format_currency)
    display_monthly["Net"] = monthly_raw["Net"].apply(format_currency)

    st.dataframe(display_monthly, use_container_width=True, hide_index=True)

    st.plotly_chart(
        expense_trend_line(df),
        use_container_width=True,
        key="analytics_trend",
    )
