import streamlit as st
import pandas as pd
from sqlalchemy import text

from database import engine, initialize_database
from config.style import load_css

from views.dashboard import render_dashboard
from views.live_monitoring import render_live_monitoring
from views.traffic_analysis import render_traffic_analysis
from views.security_alerts import render_security_alerts
from views.model_performance import render_model_performance


# Page configuration
st.set_page_config(
    page_title="NIDS | Network Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load styling
load_css()


# Ensure the required MySQL tables exist before querying them
initialize_database()


# Database loader
@st.cache_data(ttl=5)
def load_data(query):
    with engine.connect() as connection:
        return pd.read_sql(text(query), connection)


# Load database records
traffic = load_data(
    "SELECT * FROM traffic_logs ORDER BY timestamp DESC"
)

alerts = load_data(
    "SELECT * FROM security_alerts ORDER BY timestamp DESC"
)


# Calculate dashboard metrics
total_flows = len(traffic)

if not traffic.empty:
    total_threats = int(
        (traffic["prediction"].str.upper() != "BENIGN").sum()
    )
else:
    total_threats = 0

benign_flows = total_flows - total_threats

threat_rate = (
    (total_threats / total_flows) * 100
    if total_flows > 0 else 0
)



# Sidebar
with st.sidebar:

    # Branding
    st.title("🛡️ NIDS")

    st.caption(
        "NETWORK INTRUSION DETECTION SYSTEM"
    )

    st.divider()

    # Navigation
    st.markdown("### Navigation")

    page = st.radio(
        "Select Page",
        [
            "Dashboard",
            "Live Monitoring",
            "Traffic Analysis",
            "Security Alerts",
            "Model Performance"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    # System status
    st.markdown("### System Status")

    st.success("MySQL Database Connected")

    st.info("CSV Analysis Mode")

    st.warning("Live Packet Capture Not Connected")

    st.divider()

    # Refresh button
    if st.button(
        "🔄 Refresh Data",
        width="stretch"
    ):
        st.cache_data.clear()
        st.rerun()

    st.divider()

    # Project information
    st.caption("**NIDS Project**")
    st.caption("Machine Learning Based Intrusion Detection")
    st.caption("Random Forest | CICIDS2017")
    st.caption("2026")


# Page routing
if page == "Dashboard":
    render_dashboard(
        traffic,
        alerts,
        total_flows,
        total_threats,
        benign_flows,
        threat_rate
    )

elif page == "Live Monitoring":
    render_live_monitoring(traffic, alerts)

elif page == "Traffic Analysis":
    render_traffic_analysis(traffic)

elif page == "Security Alerts":
    render_security_alerts(alerts)

elif page == "Model Performance":
    render_model_performance()