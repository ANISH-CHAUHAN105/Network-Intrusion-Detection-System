
import streamlit as st
import pandas as pd


def render_security_alerts(alerts):
    st.title("Security Alerts")
    st.caption(
        "Review, filter and investigate detected security incidents."
    )

    if alerts.empty:
        st.info("No security alerts available.")
        return

    data = alerts.copy()

    # Normalize text fields
    data["severity"] = data["severity"].fillna(
        "Unknown"
    ).astype(str)

    data["attack_type"] = data["attack_type"].fillna(
        "Unknown"
    ).astype(str)

    # Alert metrics
    st.subheader("Alert Overview")

    severity_values = data["severity"].str.upper()

    total = len(data)
    critical = int((severity_values == "CRITICAL").sum())
    high = int((severity_values == "HIGH").sum())
    medium = int((severity_values == "MEDIUM").sum())

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Alerts", f"{total:,}")
    col2.metric("Critical Alerts", f"{critical:,}")
    col3.metric("High Severity", f"{high:,}")
    col4.metric("Medium Severity", f"{medium:,}")

    st.divider()

    # Filters
    st.subheader("Filter Security Incidents")

    col1, col2 = st.columns(2)

    with col1:
        severities = ["All"] + sorted(
            data["severity"].unique().tolist()
        )

        selected_severity = st.selectbox(
            "Severity",
            severities
        )

    with col2:
        attack_types = ["All"] + sorted(
            data["attack_type"].unique().tolist()
        )

        selected_attack = st.selectbox(
            "Attack Type",
            attack_types
        )

    search = st.text_input(
        "Search Alert Description",
        placeholder="Enter a keyword..."
    )

    # Apply filters
    filtered = data.copy()

    if selected_severity != "All":
        filtered = filtered[
            filtered["severity"] == selected_severity
        ]

    if selected_attack != "All":
        filtered = filtered[
            filtered["attack_type"] == selected_attack
        ]

    if search.strip():
        filtered = filtered[
            filtered["description"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.divider()

    st.subheader("Security Incident Records")

    st.caption(f"Showing {len(filtered):,} matching alerts.")

    # Select useful columns
    preferred_columns = [
        "id",
        "timestamp",
        "source_ip",
        "destination_ip",
        "attack_type",
        "severity",
        "description"
    ]

    display_columns = [
        column for column in preferred_columns
        if column in filtered.columns
    ]

    display_data = filtered[display_columns].dropna(
        axis=1,
        how="all"
    )

    if not display_data.empty:
        st.dataframe(
            display_data,
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No matching security incidents found.")

    # CSV export
    csv = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Alerts (CSV)",
        data=csv,
        file_name="security_alerts.csv",
        mime="text/csv",
        disabled=filtered.empty
    )
