
import streamlit as st
import pandas as pd


def render_traffic_analysis(traffic):
    st.title("Traffic Analysis")
    st.caption(
        "Explore, filter, and export network traffic records."
    )

    if traffic.empty:
        st.info("No traffic data available.")
        return

    data = traffic.copy()

    # Normalize classification for filtering
    data["classification"] = data["prediction"].apply(
        lambda value: (
            "BENIGN"
            if str(value).upper() == "BENIGN"
            else "MALICIOUS"
        )
    )

    st.subheader("Traffic Filters")

    col1, col2, col3 = st.columns(3)

    with col1:
        classifications = ["All", "BENIGN", "MALICIOUS"]

        selected_classification = st.selectbox(
            "Classification",
            classifications
        )

    with col2:
        protocols = ["All"] + sorted(
            data["protocol"].dropna().astype(str).unique().tolist()
        )

        selected_protocol = st.selectbox(
            "Protocol",
            protocols
        )

    with col3:
        ports = ["All"] + sorted(
            data["destination_port"].dropna().unique().tolist()
        )

        selected_port = st.selectbox(
            "Destination Port",
            ports
        )

    ip_search = st.text_input(
        "Search Source or Destination IP",
        placeholder="Enter an IP address..."
    )

    # Apply filters
    filtered = data.copy()

    if selected_classification != "All":
        filtered = filtered[
            filtered["classification"] == selected_classification
        ]

    if selected_protocol != "All":
        filtered = filtered[
            filtered["protocol"].astype(str) == selected_protocol
        ]

    if selected_port != "All":
        filtered = filtered[
            filtered["destination_port"] == selected_port
        ]

    if ip_search.strip():
        ip_mask = (
            filtered["source_ip"].astype(str).str.contains(
                ip_search, case=False, na=False
            )
            |
            filtered["destination_ip"].astype(str).str.contains(
                ip_search, case=False, na=False
            )
        )
        filtered = filtered[ip_mask]

    # Metrics
    st.divider()
    st.subheader("Traffic Summary")

    total = len(filtered)

    threats = int(
        (filtered["classification"] == "MALICIOUS").sum()
    )

    benign = total - threats

    threat_rate = (
        threats / total * 100 if total > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Filtered Flows", f"{total:,}")
    col2.metric("Threats Found", f"{threats:,}")
    col3.metric("Benign Flows", f"{benign:,}")
    col4.metric("Threat Rate", f"{threat_rate:.2f}%")

    st.divider()

    # Records table
    st.subheader("Filtered Traffic Records")

    # Remove completely empty columns
    display_data = filtered.dropna(axis=1, how="all").copy()

    # Remove internal helper column
    display_data.drop(
        columns=["classification"],
        errors="ignore",
        inplace=True
    )

    # Show most useful columns first
    preferred_columns = [
        "id",
        "timestamp",
        "source_ip",
        "destination_ip",
        "source_port",
        "destination_port",
        "protocol",
        "flow_duration",
        "prediction",
        "confidence"
    ]

    ordered_columns = [
        column for column in preferred_columns
        if column in display_data.columns
    ]

    remaining_columns = [
        column for column in display_data.columns
        if column not in ordered_columns
    ]

    display_data = display_data[
        ordered_columns + remaining_columns
    ]

    if not display_data.empty:
        st.dataframe(
            display_data,
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No records match the selected filters.")

    # CSV export
    csv = filtered.drop(
        columns=["classification"],
        errors="ignore"
    ).to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Data (CSV)",
        data=csv,
        file_name="filtered_traffic.csv",
        mime="text/csv",
        disabled=filtered.empty
    )
