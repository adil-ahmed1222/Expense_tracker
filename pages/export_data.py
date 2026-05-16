"""
Export transactions to CSV with optional filters.
"""

from datetime import date

import streamlit as st

import database as db
from utils.helpers import EXPORT_CSV_PATH, export_to_csv, transactions_to_dataframe
from utils.styles import page_header


def render() -> None:
    """Render export page with filters and download."""
    page_header(
        "Export Data",
        "Download your transaction history as CSV",
        "📤",
    )

    from datetime import date

    all_time = st.checkbox("📅 All time", value=True, key="export_all_time")
    col1, col2, col3 = st.columns(3)
    date_from_str, date_to_str = None, None
    if not all_time:
        with col1:
            date_from = st.date_input("From date", value=date.today().replace(day=1), key="export_from")
            date_from_str = date_from.isoformat()
        with col2:
            date_to = st.date_input("To date", value=date.today(), key="export_to")
            date_to_str = date_to.isoformat()
    with col3:
        categories = ["All"] + db.get_categories()
        category = st.selectbox("Category", categories, key="export_category")

    tx_type = st.selectbox(
        "Transaction type",
        ["All", "Income", "Expense"],
        key="export_type",
    )

    transactions = db.get_all_transactions(
        date_from=date_from_str,
        date_to=date_to_str,
        category=category,
        tx_type=tx_type,
    )

    st.info(f"📦 **{len(transactions)}** transaction(s) ready to export.")

    if transactions:
        preview_df = transactions_to_dataframe(transactions)
        st.subheader("Preview")
        st.dataframe(preview_df, use_container_width=True, hide_index=True)

    col_a, col_b = st.columns(2)

    with col_a:
        if st.button("💾 Export to CSV File", type="primary", use_container_width=True):
            try:
                path = export_to_csv(transactions)
                st.session_state["export_path"] = str(path)
                st.success(f"✅ Exported successfully to `{path}`")
            except Exception as exc:
                st.error(f"Export failed: {exc}")

    with col_b:
        if transactions:
            try:
                path = export_to_csv(transactions)
                csv_bytes = path.read_bytes()
                st.download_button(
                    label="⬇️ Download CSV",
                    data=csv_bytes,
                    file_name="transactions.csv",
                    mime="text/csv",
                    use_container_width=True,
                )
            except Exception as exc:
                st.error(f"Download preparation failed: {exc}")
        else:
            st.button(
                "⬇️ Download CSV",
                disabled=True,
                use_container_width=True,
                help="Add transactions first",
            )

    if EXPORT_CSV_PATH.exists():
        st.caption(f"Default export path: `{EXPORT_CSV_PATH}`")

    # Clear all data (optional admin action)
    with st.expander("⚠️ Danger zone"):
        st.warning("This will permanently delete all transactions from the database.")
        if st.button("Delete all transactions", type="secondary"):
            all_tx = db.get_all_transactions()
            deleted = 0
            for tx in all_tx:
                if db.delete_transaction(tx["id"]):
                    deleted += 1
            st.success(f"Deleted {deleted} transaction(s).")
            st.rerun()
