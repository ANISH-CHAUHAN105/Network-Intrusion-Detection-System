
import streamlit as st


def load_css():
    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Global typography */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: var(--background-color);
        color: var(--text-color);
    }

    /* Main content */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2.5rem;
        max-width: 1500px;
    }

    h1 {
        font-size: 2rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.8px;
    }

    h2 {
        font-size: 1.45rem !important;
        font-weight: 700 !important;
    }

    h3 {
        font-size: 1.15rem !important;
        font-weight: 700 !important;
    }

    p, label {
        color: var(--text-color);
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: var(--secondary-background-color);
        border-right: 1px solid var(--border-color);
    }

    [data-testid="stSidebar"] h1 {
        color: var(--primary-color);
        font-weight: 800;
    }

    [data-testid="stSidebar"] p {
        color: var(--text-color);
    }

    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 8px;
    }

    /* Metric cards */
    .metric-card {
        background: var(--secondary-background-color);
        border: 1px solid var(--border-color);
        border-radius: 14px;
        padding: 20px;
        min-height: 125px;
        transition: border-color 0.2s ease;
    }

    .metric-card:hover {
        border-color: var(--primary-color);
    }

    .metric-label {
        color: var(--text-color);
        opacity: 0.7;
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }

    .metric-value {
        color: var(--text-color);
        font-size: 30px;
        font-weight: 800;
        margin-top: 10px;
    }

    .metric-sub {
        color: var(--text-color);
        opacity: 0.65;
        font-size: 12px;
        margin-top: 5px;
    }

    /* Status indicators */
    .status-dot {
        color: #eab308;
        font-weight: 700;
    }

    .top-tag {
        background-color: var(--secondary-background-color);
        color: var(--primary-color);
        border: 1px solid var(--border-color);
        border-radius: 20px;
        padding: 6px 12px;
        font-size: 12px;
        font-weight: 700;
    }

    /* Tables */
    div[data-testid="stDataFrame"] {
        border: 1px solid var(--border-color);
        border-radius: 12px;
        overflow: hidden;
    }

    /* Buttons */
    .stButton button,
    .stDownloadButton button {
        border-radius: 9px;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        border-color: var(--primary-color);
    }

    /* Input fields */
    .stTextInput input,
    .stSelectbox div[data-baseweb="select"] {
        border-radius: 8px;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        border-radius: 12px;
    }

    /* Dividers */
    hr {
        border-color: var(--border-color);
        opacity: 0.7;
    }

    /* Responsive layout */
    @media (max-width: 768px) {
        .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
        }

        h1 {
            font-size: 1.6rem !important;
        }

        .metric-value {
            font-size: 24px;
        }
    }

    </style>
    """, unsafe_allow_html=True)
