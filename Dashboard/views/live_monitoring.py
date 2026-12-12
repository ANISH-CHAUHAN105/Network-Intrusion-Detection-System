import plotly.graph_objects as go
import streamlit as st
import pandas as pd
from sqlalchemy import text

from database import engine
from predictor import predict_traffic


def safe_int(value):
    if pd.isna(value):
        return None
    return int(value)


def safe_float(value):
    if pd.isna(value):
        return None
    return float(value)


def get_protocol(value):
    if pd.isna(value):
        return None

    protocols = {
        1: "ICMP",
        6: "TCP",
        17: "UDP"
    }

    try:
        number = int(value)
        return protocols.get(number, str(number))
    except (ValueError, TypeError):
        return str(value)


def save_predictions(data, results):

    traffic_query = text("""
        INSERT INTO traffic_logs
        (source_ip, destination_ip, source_port,
         destination_port, protocol, flow_duration,
         prediction, confidence)
        VALUES
        (:source_ip, :destination_ip, :source_port,
         :destination_port, :protocol, :flow_duration,
         :prediction, :confidence)
    """)

    alert_query = text("""
        INSERT INTO security_alerts
        (source_ip, destination_ip, attack_type,
         severity, description)
        VALUES
        (:source_ip, :destination_ip, :attack_type,
         :severity, :description)
    """)

    total_saved = 0
    total_alerts = 0

    # Use a single transaction so both tables stay consistent.
    with engine.begin() as connection:

        valid_indices = results.index.tolist()

        # Save only rows that received predictions.
        for start in range(0, len(valid_indices), 1000):

            batch_indices = valid_indices[start:start + 1000]
            traffic_batch = []

            for i in batch_indices:

                row = data.loc[i]

                traffic_batch.append({
                    "source_ip": None,
                    "destination_ip": None,
                    "source_port": None,

                    "destination_port": safe_int(
                        row.get("Destination Port", None)
                    ),

                    "protocol": get_protocol(
                        row.get("Protocol", None)
                    ),

                    "flow_duration": safe_float(
                        row.get("Flow Duration", None)
                    ),

                    "prediction": str(
                        results.loc[i, "prediction"]
                    ),

                    "confidence": float(
                        results.loc[i, "confidence"]
                    )
                })

            if traffic_batch:
                connection.execute(traffic_query, traffic_batch)
                total_saved += len(traffic_batch)

        # Generate alerts for malicious predictions.
        malicious_indices = results.index[
            results["prediction"] == "MALICIOUS"
        ].tolist()

        for start in range(0, len(malicious_indices), 1000):

            batch_indices = malicious_indices[start:start + 1000]
            alerts_batch = []

            for i in batch_indices:

                confidence = float(
                    results.loc[i, "confidence"]
                )

                alerts_batch.append({
                    "source_ip": None,
                    "destination_ip": None,
                    "attack_type": "MALICIOUS",
                    "severity": "High",
                    "description": (
                        f"ML model detected malicious network traffic. "
                        f"CSV row: {i + 1}, "
                        f"confidence: {confidence:.4f}"
                    )
                })

            if alerts_batch:
                connection.execute(alert_query, alerts_batch)
                total_alerts += len(alerts_batch)

    return total_saved, total_alerts


def render_live_monitoring(traffic, alerts):

    st.title("Network Traffic Monitoring")
    st.caption(
        "Analyze network traffic using the trained Random Forest model."
    )

    st.info(
        "CSV Analysis Mode: Upload CICIDS2017 network flow data "
        "for classification. Automatic live packet capture "
        "is not connected yet."
    )

    # Upload section
    st.subheader("1. Upload Network Traffic")

    uploaded_file = st.file_uploader(
        "Choose a CICIDS2017 CSV file",
        type=["csv"],
        key="nids_csv_upload"
    )

    if uploaded_file is not None:

        st.success(f"Selected file: {uploaded_file.name}")

        if st.button(
            "Analyze Network Traffic",
            type="primary",
            width="stretch"
        ):

            try:
                with st.spinner("Reading network traffic data..."):
                    uploaded_data = pd.read_csv(uploaded_file)

                if uploaded_data.empty:
                    st.error("The uploaded CSV file is empty.")

                else:
                    with st.spinner(
                        "Running Random Forest classification..."
                    ):
                        results = predict_traffic(uploaded_data)

                    st.session_state["nids_uploaded_data"] = uploaded_data
                    st.session_state["nids_results"] = results
                    st.session_state["nids_saved"] = False

                    st.success(
                        "Network traffic classification completed!"
                    )

            except Exception as e:
                st.error(f"Analysis failed: {e}")

                st.session_state.pop("nids_uploaded_data", None)
                st.session_state.pop("nids_results", None)
                st.session_state["nids_saved"] = False

    # Prediction results
    if "nids_results" in st.session_state:

        results = st.session_state["nids_results"]
        uploaded_data = st.session_state["nids_uploaded_data"]

        st.divider()
        st.subheader("2. Classification Results")

        total = len(results)

        benign = int(
            (results["prediction"] == "BENIGN").sum()
        )

        malicious = int(
            (results["prediction"] == "MALICIOUS").sum()
        )

        skipped = len(uploaded_data) - total

        col1, col2, col3 = st.columns(3)

        col1.metric("Classified Flows", f"{total:,}")
        col2.metric("Benign Flows", f"{benign:,}")
        col3.metric("Malicious Flows", f"{malicious:,}")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Average Prediction Confidence",
                f"{results['confidence'].mean() * 100:.2f}%"
            )

        with col2:
            st.metric("Invalid Rows Skipped", f"{skipped:,}")

        # Prediction distribution
        st.subheader("Traffic Classification")

        if total > 0:
            classification_counts = results["prediction"].value_counts()

            fig = go.Figure(
                data=[
                    go.Pie(
                        labels=classification_counts.index,
                        values=classification_counts.values,
                        hole=0.55
                    )
                ]
            )

            fig.update_layout(
                title="Benign vs Malicious Traffic",
                height=350
            )

            st.plotly_chart(fig, width="stretch")

        # Results table
        display_results = uploaded_data.loc[results.index].copy()

        display_results["Prediction"] = results["prediction"]
        display_results["Confidence"] = results["confidence"]

        st.subheader("Detailed Prediction Records")

        st.caption(
            "Showing the first 1,000 classified records."
        )

        st.dataframe(
            display_results.head(1000),
            width="stretch",
            hide_index=True
        )

        # Download results
        csv_output = display_results.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Prediction Results (CSV)",
            data=csv_output,
            file_name="nids_predictions.csv",
            mime="text/csv"
        )

        st.divider()

        # Database saving
        st.subheader("3. Save Results to Database")

        if st.session_state.get("nids_saved", False):

            st.success(
                "These prediction results have already been saved to MySQL."
            )

        else:

            if st.button(
                "Save Results to MySQL",
                type="primary",
                width="stretch"
            ):

                try:
                    with st.spinner("Saving records to MySQL..."):

                        saved, alert_count = save_predictions(
                            uploaded_data,
                            results
                        )

                    st.session_state["nids_saved"] = True

                    st.success(
                        f"Successfully saved {saved:,} traffic records "
                        f"and {alert_count:,} security alerts."
                    )

                    st.cache_data.clear()

                except Exception as e:
                    st.error(f"Database saving failed: {e}")

    # Existing database records
    st.divider()
    st.subheader("4. Recorded Network Activity")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Recorded Flows", f"{len(traffic):,}")
    col2.metric("Total Security Alerts", f"{len(alerts):,}")

    if not traffic.empty:
        threats = (
            traffic["prediction"].str.upper() != "BENIGN"
        ).sum()
    else:
        threats = 0

    col3.metric("Detected Threats", f"{int(threats):,}")
