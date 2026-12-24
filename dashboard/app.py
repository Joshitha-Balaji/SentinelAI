import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="SentinelAI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SENTINELAI")
st.subheader("Agentic Incident Detection & Root Cause Diagnosis")

st.success("System Status: Operational | Access Mode: READ-ONLY")

if st.button("Run Investigation"):
    import subprocess
    result = subprocess.run(
        ["python", "src/main.py"],
        capture_output=True,
        text=True
    )
    st.code(result.stdout)

if os.path.exists("dataset/server_metrics.csv"):

    data = pd.read_csv("dataset/server_metrics.csv")

    st.header("Server Monitoring")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Servers", data["server"].nunique())
    c2.metric("Monitoring Records", len(data))
    c3.metric("Average CPU", f"{data['cpu_usage'].mean():.2f}%")

    fig = px.line(
        data,
        x="timestamp",
        y="cpu_usage",
        color="server",
        title="Server CPU Monitoring"
    )

    st.plotly_chart(fig, use_container_width=True)

    if os.path.exists("reports/root_cause_report.csv"):

        st.header("Root Cause Diagnosis")

        report = pd.read_csv("reports/root_cause_report.csv")

        st.dataframe(report, use_container_width=True)

        st.header("Investigation Evidence")

        for _, row in report.iterrows():

            st.subheader(row["server"])

            st.write("Probable Cause:", row["probable_root_cause"])

            st.write("Evidence:", row["supporting_evidence"])

            st.write("Confidence:", str(row["confidence_score"]) + "%")

            st.write("Access:", row["system_access"])

else:
    st.warning("Run the investigation to generate monitoring data.")