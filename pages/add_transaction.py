"""
Add / edit / delete transactions (CRUD).
"""

from datetime import date

import streamlit as st

import database as db
from utils.helpers import get_categories_for_type, parse_date
from utils.styles import page_header


def render() -> None:
    """Render add transaction form and manage existing records."""
    page_header(
        "Add Transaction",
        "Record income or expenses and manage your transaction history",
        "➕",
    )

    tab_add, tab_manage = st.tabs(["🆕 New Transaction", "✏️ Manage Transactions"])

    with tab_add:
        _render_add_form()

    with tab_manage:
        _render_manage_section()


def _render_add_form() -> None:
    """Form to create a new transaction."""
    with st.form("add_transaction_form", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            tx_type = st.selectbox("Type", ["Income", "Expense"], key="add_type")
            amount = st.number_input(
                "Amount (₹)",
                min_value=0.01,
                value=100.0,
                step=50.0,
                format="%.2f",
            )
            tx_date = st.date_input("Date", value=date.today())

        with col2:
            categories = get_categories_for_type(tx_type)
            category = st.selectbox("Category", categories, key="add_category")
            description = st.text_area(
                "Description",
                placeholder="e.g. Monthly groceries, salary credit...",
                height=100,
            )

        submitted = st.form_submit_button("💾 Save Transaction", type="primary", use_container_width=True)

        if submitted:
            if amount <= 0:
                st.error("Amount must be greater than zero.")
                return
            try:
                tx_id = db.add_transaction(
                    tx_type=tx_type,
                    amount=amount,
                    category=category,
                    description=description or "—",
                    date=parse_date(tx_date),
                )
                st.session_state["last_added_id"] = tx_id
                st.success(f"✅ Transaction saved successfully! (ID: {tx_id})")
                st.balloons()
            except Exception as exc:
                st.error(f"Failed to save transaction: {exc}")


def _render_manage_section() -> None:
    """List, update, and delete transactions."""
    transactions = db.get_all_transactions()

    if not transactions:
        st.info("No transactions to manage.")
        return

    options = {
        f"#{t['id']} | {t['date']} | {t['type']} | ₹{t['amount']:,.2f} | {t['category']}": t["id"]
        for t in transactions
    }

    selected_label = st.selectbox("Select transaction to edit or delete", list(options.keys()))
    selected_id = options[selected_label]
    tx = db.get_transaction(selected_id)

    if not tx:
        st.warning("Transaction not found.")
        return

    with st.form("edit_transaction_form"):
        col1, col2 = st.columns(2)

        with col1:
            edit_type = st.selectbox(
                "Type",
                ["Income", "Expense"],
                index=0 if tx["type"] == "Income" else 1,
            )
            edit_amount = st.number_input(
                "Amount (₹)",
                min_value=0.01,
                value=float(tx["amount"]),
                step=50.0,
                format="%.2f",
            )
            edit_date = st.date_input(
                "Date",
                value=date.fromisoformat(tx["date"]),
            )

        with col2:
            edit_categories = get_categories_for_type(edit_type)
            default_cat_idx = (
                edit_categories.index(tx["category"])
                if tx["category"] in edit_categories
                else 0
            )
            edit_category = st.selectbox(
                "Category",
                edit_categories,
                index=default_cat_idx,
            )
            edit_description = st.text_area(
                "Description",
                value=tx.get("description", "") or "",
                height=100,
            )

        btn_col1, btn_col2, btn_col3 = st.columns(3)
        with btn_col1:
            update_clicked = st.form_submit_button("🔄 Update", use_container_width=True)
        with btn_col2:
            delete_clicked = st.form_submit_button("🗑️ Delete", use_container_width=True)
        with btn_col3:
            st.form_submit_button("Cancel", use_container_width=True)

        if update_clicked:
            try:
                updated = db.update_transaction(
                    selected_id,
                    edit_type,
                    edit_amount,
                    edit_category,
                    edit_description or "—",
                    parse_date(edit_date),
                )
                if updated:
                    st.success("✅ Transaction updated successfully!")
                    st.rerun()
                else:
                    st.warning("No changes were made.")
            except Exception as exc:
                st.error(f"Update failed: {exc}")

        if delete_clicked:
            try:
                deleted = db.delete_transaction(selected_id)
                if deleted:
                    st.success("✅ Transaction deleted successfully!")
                    st.rerun()
                else:
                    st.warning("Could not delete transaction.")
            except Exception as exc:
                st.error(f"Delete failed: {exc}")
