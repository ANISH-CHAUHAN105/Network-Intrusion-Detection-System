import plotly.express as px

def traffic_classification_chart(traffic):
    classification = traffic["prediction"].str.upper().apply(
        lambda value: "BENIGN" if value == "BENIGN" else "MALICIOUS"
    )

    classification_counts = classification.value_counts()

    fig = px.pie(
        values=classification_counts.values,
        names=classification_counts.index,
        hole=0.55,
        title="Benign vs Malicious Traffic"
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    return fig



def attack_distribution_chart(traffic):
    attack_data = traffic[
        traffic["prediction"].str.upper() != "BENIGN"
    ]

    attack_counts = attack_data["prediction"].value_counts()

    fig = px.bar(
        x=attack_counts.index,
        y=attack_counts.values,
        labels={
            "x": "Attack Type",
            "y": "Number of Flows"
        },
        title="Detected Attack Types"
    )

    return fig