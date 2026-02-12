import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("final_Thales_Group_Manufacturing.csv")

st.title("Smart Factory Health & Efficiency Dashboard")

# Sidebar filters
st.sidebar.header("Filters")

machine = st.sidebar.selectbox(
    "Select Machine",
    df["Machine_ID"].unique()
)

mode = st.sidebar.selectbox(
    "Select Operation Mode",
    df["Operation_Mode"].unique()
)

filtered_df = df[
    (df["Machine_ID"] == machine) &
    (df["Operation_Mode"] == mode)
]

# Factory Overview

st.header("Factory Overview")

eff_count = df["Efficiency_Status"].value_counts().reset_index()

fig1 = px.pie(
    eff_count,
    names="Efficiency_Status",
    values="count",
    title="Efficiency Distribution"
)

st.plotly_chart(fig1)


# Machine Health Dashboard


st.header("Machine Health Dashboard")

fig2 = px.line(
    filtered_df,
    y="Temperature_C",
    title="Temperature Trend"
)

st.plotly_chart(fig2)

fig3 = px.line(
    filtered_df,
    y="Vibration_Hz",
    title="Vibration Trend"
)

st.plotly_chart(fig3)



# Production Dashboard


st.header("Production Performance")

fig4 = px.line(
    filtered_df,
    y="Production_Speed_units_per_hr",
    title="Production Speed"
)

st.plotly_chart(fig4)



# Quality Dashboard


st.header("Quality Monitoring")

fig5 = px.line(
    filtered_df,
    y="Quality_Control_Defect_Rate_%",
    title="Defect Rate"
)

st.plotly_chart(fig5)



# Machine Health Score


st.header("Machine Health Score")

health_score = filtered_df["Machine_Health_Index"].mean()

st.metric(
    label="Health Score",
    value=round(health_score,2)
)
