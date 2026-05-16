"""
Plotly chart builders for dashboard and analytics pages.
"""

from typing import Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Consistent dark-theme chart layout
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#e2e8f0", family="Segoe UI, sans-serif"),
    margin=dict(l=20, r=20, t=50, b=20),
    legend=dict(bgcolor="rgba(0,0,0,0)"),
)

COLOR_INCOME = "#48bb78"
COLOR_EXPENSE = "#fc8181"
PIE_COLORS = px.colors.qualitative.Set2


def _empty_figure(message: str) -> go.Figure:
    """Return a placeholder figure when no data is available."""
    fig = go.Figure()
    fig.add_annotation(
        text=message,
        xref="paper",
        yref="paper",
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(size=16, color="#a0aec0"),
    )
    fig.update_layout(**CHART_LAYOUT, height=350)
    return fig


def category_pie_chart(df: pd.DataFrame, tx_type: str = "Expense") -> go.Figure:
    """Pie chart of spending or income by category."""
    filtered = df[df["type"].str.lower() == tx_type.lower()] if not df.empty else df
    if filtered.empty:
        return _empty_figure(f"No {tx_type.lower()} data to display")

    grouped = filtered.groupby("category", as_index=False)["amount"].sum()
    fig = px.pie(
        grouped,
        values="amount",
        names="category",
        title=f"{tx_type} by Category",
        color_discrete_sequence=PIE_COLORS,
        hole=0.4,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(**CHART_LAYOUT, height=400, showlegend=True)
    return fig


def monthly_bar_chart(df: pd.DataFrame) -> go.Figure:
    """Grouped bar chart of monthly income vs expense."""
    if df.empty:
        return _empty_figure("No transaction data for monthly analysis")

    work = df.copy()
    work["date"] = pd.to_datetime(work["date"])
    work["month"] = work["date"].dt.to_period("M").astype(str)

    monthly = (
        work.groupby(["month", "type"], as_index=False)["amount"]
        .sum()
        .pivot(index="month", columns="type", values="amount")
        .fillna(0)
        .reset_index()
    )

    fig = go.Figure()
    if "Income" in monthly.columns:
        fig.add_trace(
            go.Bar(
                name="Income",
                x=monthly["month"],
                y=monthly["Income"],
                marker_color=COLOR_INCOME,
            )
        )
    if "Expense" in monthly.columns:
        fig.add_trace(
            go.Bar(
                name="Expense",
                x=monthly["month"],
                y=monthly["Expense"],
                marker_color=COLOR_EXPENSE,
            )
        )

    if len(fig.data) == 0:
        return _empty_figure("No monthly data available")

    fig.update_layout(
        **CHART_LAYOUT,
        barmode="group",
        title="Monthly Income vs Expense",
        xaxis_title="Month",
        yaxis_title="Amount (₹)",
        height=400,
    )
    return fig


def expense_trend_line(df: pd.DataFrame) -> go.Figure:
    """Line chart of daily expense trend."""
    expenses = df[df["type"].str.lower() == "expense"].copy() if not df.empty else df
    if expenses.empty:
        return _empty_figure("No expense trend data")

    expenses["date"] = pd.to_datetime(expenses["date"])
    daily = expenses.groupby("date", as_index=False)["amount"].sum()

    fig = px.line(
        daily,
        x="date",
        y="amount",
        title="Daily Expense Trend",
        markers=True,
        color_discrete_sequence=[COLOR_EXPENSE],
    )
    fig.update_layout(**CHART_LAYOUT, height=350, xaxis_title="Date", yaxis_title="Amount (₹)")
    return fig


def type_comparison_bar(df: pd.DataFrame) -> go.Figure:
    """Simple bar comparing total income and expense."""
    if df.empty:
        return _empty_figure("No data for comparison")

    totals = df.groupby("type")["amount"].sum().reset_index()
    colors = [COLOR_INCOME if t == "Income" else COLOR_EXPENSE for t in totals["type"]]

    fig = go.Figure(
        data=[
            go.Bar(
                x=totals["type"],
                y=totals["amount"],
                marker_color=colors,
                text=totals["amount"].apply(lambda x: f"₹{x:,.0f}"),
                textposition="auto",
            )
        ]
    )
    fig.update_layout(
        **CHART_LAYOUT,
        title="Income vs Expense Overview",
        height=350,
        yaxis_title="Amount (₹)",
    )
    return fig
