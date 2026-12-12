
import streamlit as st
import pandas as pd
import plotly.graph_objects as go


def render_model_performance():
    st.title("Model Performance")
    st.caption("Evaluation results of the trained Random Forest classifier.")

    # Evaluation results from the trained model
    tn = 418649
    fp = 363
    fn = 259
    tp = 84889

    total_test_samples = tn + fp + fn + tp

    # Calculate evaluation metrics
    accuracy = (tp + tn) / total_test_samples
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    f1_score = 2 * precision * recall / (precision + recall)

    fpr = fp / (fp + tn)
    fnr = fn / (fn + tp)

    st.success("Model successfully trained and evaluated.")

    # Dataset information
    st.subheader("Dataset Information")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Dataset", "CICIDS2017")

    with col2:
        st.metric("Model Status", "Completed")

    with col3:
        st.metric("Training Samples", "400,000")

    with col4:
        st.metric("Testing Samples", f"{total_test_samples:,}")

    st.divider()

    # Evaluation metrics
    st.subheader("Evaluation Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Accuracy", f"{accuracy * 100:.2f}%")

    with col2:
        st.metric("Precision", f"{precision * 100:.2f}%")

    with col3:
        st.metric("Recall", f"{recall * 100:.2f}%")

    with col4:
        st.metric("F1 Score", f"{f1_score * 100:.2f}%")

    st.caption(
        "Precision, Recall and F1 Score are calculated for the "
        "MALICIOUS class."
    )

    st.divider()

    # Confusion matrix
    st.subheader("Confusion Matrix")

    confusion_matrix = [[tn, fp], [fn, tp]]

    fig = go.Figure(
        data=go.Heatmap(
            z=confusion_matrix,
            x=["BENIGN", "MALICIOUS"],
            y=["BENIGN", "MALICIOUS"],
            text=[
                [f"{tn:,}", f"{fp:,}"],
                [f"{fn:,}", f"{tp:,}"]
            ],
            texttemplate="%{text}",
            textfont={"size": 18},
            colorscale="Blues",
            showscale=True
        )
    )

    fig.update_layout(
        xaxis_title="Predicted Label",
        yaxis_title="Actual Label",
        height=400,
        margin=dict(l=40, r=40, t=30, b=40)
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(
        "Rows represent actual labels; columns represent predicted labels."
    )

    st.divider()

    # Additional evaluation metrics
    st.subheader("Additional Metrics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("False Positive Rate", f"{fpr * 100:.4f}%")

    with col2:
        st.metric("False Negative Rate", f"{fnr * 100:.4f}%")

    st.info(
        "This is a binary classification model. It identifies network "
        "traffic as BENIGN or MALICIOUS; it does not currently identify "
        "specific attack categories."
    )
