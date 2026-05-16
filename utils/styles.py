"""
Custom CSS for modern dark-themed Streamlit UI.
"""

import streamlit as st


def apply_custom_styles() -> None:
    """Inject global CSS for dark theme, cards, and sidebar."""
    st.markdown(
        """
        <style>
        /* Main app background */
        .stApp {
            background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1a1a2e 0%, #0f3460 100%);
            border-right: 1px solid rgba(255, 255, 255, 0.08);
        }
        section[data-testid="stSidebar"] .stMarkdown h1,
        section[data-testid="stSidebar"] .stMarkdown h2,
        section[data-testid="stSidebar"] .stMarkdown h3 {
            color: #e8e8e8 !important;
        }

        /* Metric cards */
        div[data-testid="stMetric"] {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 16px 20px;
            backdrop-filter: blur(10px);
            box-shadow: 0 4px 24px rgba(0, 0, 0, 0.3);
        }
        div[data-testid="stMetric"] label {
            color: #a0aec0 !important;
            font-size: 0.9rem !important;
        }
        div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
            color: #f7fafc !important;
            font-weight: 700 !important;
        }

        /* Headers */
        h1, h2, h3 {
            color: #f7fafc !important;
            font-family: 'Segoe UI', system-ui, sans-serif !important;
        }

        /* Dataframes */
        .stDataFrame {
            border-radius: 12px;
            overflow: hidden;
        }

        /* Buttons */
        .stButton > button {
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.2s ease;
        }
        .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            border: none;
        }

        /* Form container */
        div[data-testid="stForm"] {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 24px;
        }

        /* Custom card class */
        .metric-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 16px;
        }
        .page-title {
            font-size: 2rem;
            font-weight: 700;
            background: linear-gradient(90deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
        }
        .subtitle {
            color: #a0aec0;
            font-size: 1rem;
            margin-bottom: 24px;
        }

        /* Hide default Streamlit multipage nav if present */
        [data-testid="stSidebarNav"] {
            display: none;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def page_header(title: str, subtitle: str = "", emoji: str = "") -> None:
    """Render a consistent page header."""
    display = f"{emoji} {title}" if emoji else title
    st.markdown(f'<p class="page-title">{display}</p>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<p class="subtitle">{subtitle}</p>', unsafe_allow_html=True)
