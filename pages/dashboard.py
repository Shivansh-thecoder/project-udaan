import streamlit as st
import pandas as pd
import plotly.express as px

from utils.load_data import load_dataset

df = load_dataset()

st.title("📊 Dashboard")

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Students",
    len(df)
)

col2.metric(
    "Average EVI",
    round(df["EVI"].mean(),2)
)

col3.metric(
    "Critical Risk",
    (df["Risk_Category"]=="Critical").sum()
)

col4.metric(
    "Dropout %",
    round(
        (
            df["Target"]=="Dropout"
        ).mean()*100,
        2
    )
)

st.divider()

risk_order = [
    "Low",
    "Medium",
    "High",
    "Critical"
]

risk_counts = (
    df["Risk_Category"]
    .value_counts()
    .reindex(risk_order)
    .reset_index()
)

risk_counts.columns = [
    "Risk Category",
    "Students"
]

risk_counts.columns = [
    "Risk Category",
    "Students"
]

fig = px.bar(
    risk_counts,
    x="Risk Category",
    y="Students",
    title="Risk Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)