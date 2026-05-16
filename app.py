"""
AI Expense Tracker — Main Streamlit application entry point.
Run with: streamlit run app.py
"""

import sys
from pathlib import Path

import streamlit as st

# Ensure project root is on the path
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import database as db
from pages import add_transaction, analytics, dashboard, export_data
from utils.helpers import LOGO_PATH, ensure_project_folders
from utils.styles import apply_custom_styles

# Page configuration (must be first Streamlit command)
st.set_page_config(
    page_title="AI Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Navigation map
PAGES = {
    "📊 Dashboard": dashboard,
    "➕ Add Transaction": add_transaction,
    "📈 Analytics": analytics,
    "📤 Export Data": export_data,
}


def init_session_state() -> None:
    """Initialize session state defaults."""
    if "initialized" not in st.session_state:
        st.session_state.initialized = True
        st.session_state.current_page = "📊 Dashboard"
        st.session_state.show_sample_data = True


def render_sidebar() -> str:
    """Render sidebar branding and navigation. Returns selected page key."""
    with st.sidebar:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=120)
        else:
            st.markdown("## 💰 AI Expense Tracker")

        st.markdown("---")
        st.markdown("### 🧭 Navigation")

        page = st.radio(
            "Go to",
            list(PAGES.keys()),
            index=list(PAGES.keys()).index(
                st.session_state.get("current_page", "📊 Dashboard")
            ),
            label_visibility="collapsed",
        )
        st.session_state.current_page = page

        st.markdown("---")
        st.markdown("#### 💡 Quick tips")
        st.caption("• Add income & expenses from **Add Transaction**")
        st.caption("• Use filters on **Dashboard** & **Analytics**")
        st.caption("• Export reports as CSV anytime")

        st.markdown("---")
        st.caption("Built with Python · Streamlit · SQLite")

    return page


def main() -> None:
    """Application entry point."""
    ensure_project_folders()
    db.init_db()
    init_session_state()

    # Optional demo data on first run
    if st.session_state.get("show_sample_data"):
        try:
            db.seed_sample_data()
        except Exception:
            pass
        st.session_state.show_sample_data = False

    apply_custom_styles()
    selected = render_sidebar()

    module = PAGES[selected]
    try:
        module.render()
    except Exception as exc:
        st.error(f"Something went wrong while loading the page: {exc}")
        st.exception(exc)


if __name__ == "__main__":
    main()
