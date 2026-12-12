
import streamlit as st

from components.metrics import metric_card
from components.charts import (
    traffic_classification_chart,
    attack_distribution_chart
)


def render_dashboard(
    traffic,
    alerts,
    total_flows,
    total_threats,
    benign_flows,
    threat_rate
):
    st.title("Network Security Dashboard")
    st.caption(
        "Centralized overview of network traffic, "
        "threat detection and security events."
    )

    # System status
    col1, col2 = st.columns([3, 1])

    with col1:
        st.success("MySQL Database Connected")

    with col2:
        st.info("CSV Analysis Mode")

    # Key metrics
    st.subheader("Network Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "Total Flows",
            f"{total_flows:,}",
            "Recorded network flows"
        )

    with col2:
        metric_card(
            "Threats Detected",
            f"{total_threats:,}",
            "Malicious traffic records"
        )

    with col3:
        metric_card(
            "Benign Traffic",
            f"{benign_flows:,}",
            "Normal network flows"
        )

    with col4:
        metric_card(
            "Threat Rate",
            f"{threat_rate:.2f}%",
            "Percentage of threats"
        )

    st.divider()

    # Charts
    st.subheader("Traffic Insights")

    left, right = st.columns(2)

    with left:
        st.markdown("**Traffic Classification**")

        if not traffic.empty:
            fig = traffic_classification_chart(traffic)
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("No traffic data available.")

    with right:
        st.markdown("**Attack Distribution**")

        if not traffic.empty:
            attack_data = traffic[
                traffic["prediction"].str.upper() != "BENIGN"
            ]

            if not attack_data.empty:
                fig = attack_distribution_chart(traffic)
                st.plotly_chart(fig, width="stretch")
            else:
                st.info("No attacks detected.")
        else:
            st.info("No traffic data available.")

    st.divider()

    # Recent alerts
    st.subheader("Recent Security Alerts")

    if not alerts.empty:
        display_columns = [
            column for column in [
                "timestamp",
                "attack_type",
                "severity",
                "description"
            ]
            if column in alerts.columns
        ]

        st.dataframe(
            alerts[display_columns].head(5),
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No security alerts available.")

    st.caption(
        "Network Intrusion Detection System | "
        "Random Forest Classification | CICIDS2017"
    )
