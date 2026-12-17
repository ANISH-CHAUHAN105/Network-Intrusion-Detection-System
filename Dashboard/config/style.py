
import streamlit as st


def load_css():
    st.markdown("""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Global typography */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        font-size: 17px;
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
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.8px;
    }

    h2 {
        font-size: 1.875rem !important;
        font-weight: 700 !important;
    }

    h3 {
        font-size: 1.45rem !important;
        font-weight: 700 !important;
    }

    p, label {
        color: var(--text-color);
        font-size: 17px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: var(--secondary-background-color);
        border-right: 1px solid var(--border-color);
    }

    [data-testid="stSidebar"] h1 {
        color: var(--primary-color);
        font-size: 28px !important;
        font-weight: 800;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label {
        color: var(--text-color);
        font-size: 16px;
    }

    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 10px;
        font-size: 16px;
    }

    /* Metric cards */
    .metric-card {
        background: var(--secondary-background-color);
        border: 1px solid var(--border-color);
        border-radius: 14px;
        padding: 22px;
        min-height: 135px;
        transition: border-color 0.2s ease;
    }

    .metric-card:hover {
        border-color: var(--primary-color);
    }

    .metric-label {
        color: var(--text-color);
        opacity: 0.7;
        font-size: 14px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }

    .metric-value {
        color: var(--text-color);
        font-size: 36px;
        font-weight: 800;
        margin-top: 10px;
    }

    .metric-sub {
        color: var(--text-color);
        opacity: 0.65;
        font-size: 14px;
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
        padding: 7px 14px;
        font-size: 14px;
        font-weight: 700;
    }

    /* Tables */
    div[data-testid="stDataFrame"] {
        border: 1px solid var(--border-color);
        border-radius: 12px;
        overflow: hidden;
        font-size: 15px;
    }

    /* Buttons */
    .stButton button,
    .stDownloadButton button {
        border-radius: 9px;
        font-size: 16px;
        font-weight: 600;
        padding: 8px 16px;
        transition: all 0.2s ease;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        border-color: var(--primary-color);
    }

    /* Input fields */
    .stTextInput input,
    .stSelectbox div[data-baseweb="select"],
    .stTextArea textarea {
        border-radius: 8px;
        font-size: 16px;
    }

    /* File uploader */
    [data-testid="stFileUploader"] {
        border-radius: 12px;
        font-size: 16px;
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
            font-size: 2rem !important;
        }

        h2 {
            font-size: 1.5rem !important;
        }

        h3 {
            font-size: 1.2rem !important;
        }

        .metric-value {
            font-size: 28px;
        }

        .metric-label {
            font-size: 12px;
        }
    }

    </style>
    """, unsafe_allow_html=True)
