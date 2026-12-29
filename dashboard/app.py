import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

from datetime import datetime, timezone
from streamlit_autorefresh import st_autorefresh

# ------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------

st.set_page_config(
    page_title="SentinelAI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ SENTINELAI")
st.subheader(
    "Agentic Incident Intelligence & Human Approval Platform"
)

st.success("System Status: Operational | Access Mode: READ-ONLY")

# Refresh dashboard every 3 seconds
st_autorefresh(interval=3000, key="sentinelai_refresh")


# ------------------------------------------------
# LIVE SERVER MONITORING
# ------------------------------------------------

st.header("🟢 LIVE SERVER MONITORING")

live_path = "dataset/live_server_metrics.csv"

if os.path.exists(live_path):

    live_data = pd.read_csv(live_path)

    if not live_data.empty:

        latest = live_data.iloc[-1]

        cpu = float(latest["cpu_usage"])
        memory = float(latest["memory_usage"])
        disk = float(latest["disk_usage"])

        sent_mb = float(latest["network_sent_bytes"]) / (1024 ** 2)
        received_mb = float(latest["network_received_bytes"]) / (1024 ** 2)

        st.caption(
            f"Last updated: {latest['timestamp']} | "
            "Source: Local Windows Laptop"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric("Live CPU Usage", f"{cpu:.2f}%")
        c2.metric("Live RAM Usage", f"{memory:.2f}%")
        c3.metric("Live Disk Usage", f"{disk:.2f}%")

        c4, c5 = st.columns(2)

        c4.metric("Network Data Sent", f"{sent_mb:.2f} MB")
        c5.metric("Network Data Received", f"{received_mb:.2f} MB")

        st.subheader("Live CPU Usage History")

        fig = px.line(
            live_data.tail(100),
            x="timestamp",
            y="cpu_usage",
            title="Real-Time CPU Utilization"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Live Memory Usage History")

        fig_memory = px.line(
            live_data.tail(100),
            x="timestamp",
            y="memory_usage",
            title="Real-Time RAM Utilization"
        )

        st.plotly_chart(fig_memory, use_container_width=True)

        st.subheader("Latest Live Metrics")

        st.dataframe(
            live_data.tail(10).iloc[::-1],
            use_container_width=True
        )

    else:
        st.warning("Waiting for live monitoring data...")

else:
    st.warning(
        "Live monitoring data not found. "
        "Start src/live_monitor.py to collect real metrics."
    )


# ------------------------------------------------
# RUN INVESTIGATION
# ------------------------------------------------

st.divider()
st.header("🔍 INCIDENT INVESTIGATION")

if st.button("Run Investigation"):

    import subprocess

    result = subprocess.run(
        ["python", "src/main.py"],
        capture_output=True,
        text=True
    )

    st.code(result.stdout)

    if result.returncode != 0:
        st.error(result.stderr)
    else:
        st.success("Investigation completed successfully.")


# ------------------------------------------------
# EXISTING SERVER MONITORING
# ------------------------------------------------

if os.path.exists("dataset/server_metrics.csv"):

    data = pd.read_csv("dataset/server_metrics.csv")

    st.header("📊 Historical Server Monitoring")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Servers", data["server"].nunique())

    c2.metric("Monitoring Records", len(data))

    c3.metric(
        "Average CPU",
        f"{data['cpu_usage'].mean():.2f}%"
    )

    fig = px.line(
        data,
        x="timestamp",
        y="cpu_usage",
        color="server",
        title="Historical Server CPU Monitoring"
    )

    st.plotly_chart(fig, use_container_width=True)


# ------------------------------------------------
# ROOT CAUSE ANALYSIS
# ------------------------------------------------

if os.path.exists("reports/root_cause_report.csv"):

    st.header("🔍 Root Cause Diagnosis")

    report = pd.read_csv(
        "reports/root_cause_report.csv"
    )

    st.dataframe(
        report,
        use_container_width=True
    )


# ------------------------------------------------
# INCIDENT INTELLIGENCE
# ------------------------------------------------

st.header("🚨 INCIDENT INTELLIGENCE")

approval_path = "reports/approval_package.json"

if os.path.exists(approval_path):

    with open(approval_path, "r", encoding="utf-8") as file:
        package = json.load(file)

    st.info(
        f"Approval Package Status: {package['package_status']}"
    )

    st.metric(
        "Total Incidents",
        package["total_incidents"]
    )

    for index, incident in enumerate(package["incidents"]):

        with st.expander(
            f"{incident['server']} | {incident['root_cause']}"
        ):

            st.write(
                "**Supporting Evidence:**",
                incident["supporting_evidence"]
            )

            st.write(
                "**Confidence:**",
                f"{incident['confidence_score']}%"
            )

            st.write(
                "**Recommended Remediation:**",
                incident["recommended_remediation"]
            )

            st.write(
                "**Risk Assessment:**",
                incident["risk_assessment"]
            )

            st.write(
                "**Impact Analysis:**",
                incident["impact_analysis"]
            )

            st.write(
                "**Validation Plan:**",
                incident["validation_plan"]
            )

            st.write(
                "**Rollback Plan:**",
                incident["rollback_plan"]
            )

            st.write(
                "**Proposed Status:**",
                incident["proposed_status"]
            )

            st.write(
                "**Approval Status:**",
                incident["approval_status"]
            )

            st.subheader("Human Approval Decision")

            decision = st.selectbox(
                "Select Engineer Decision",
                [
                    "PENDING_HUMAN_APPROVAL",
                    "APPROVE",
                    "REJECT",
                    "REQUEST_MORE_INVESTIGATION"
                ],
                key=f"decision_{index}"
            )

            if st.button(
                "Submit Decision",
                key=f"submit_{index}"
            ):

                if decision == "PENDING_HUMAN_APPROVAL":

                    st.warning("Please select a decision.")

                else:

                    decisions_path = (
                        "reports/human_approval_decisions.json"
                    )

                    if os.path.exists(decisions_path):

                        with open(
                            decisions_path,
                            "r",
                            encoding="utf-8"
                        ) as decision_file:

                            decisions = json.load(decision_file)

                    else:
                        decisions = []

                    decisions = [
                        item for item in decisions
                        if item["server"] != incident["server"]
                    ]

                    decisions.append({

                        "server": incident["server"],

                        "decision": decision,

                        "decision_timestamp_utc": datetime.now(
                            timezone.utc
                        ).isoformat(),

                        "proposed_status": "NOT_APPLIED",

                        "execution_status": "NOT_EXECUTED",

                        "system_access": "READ-ONLY"

                    })

                    with open(
                        decisions_path,
                        "w",
                        encoding="utf-8"
                    ) as decision_file:

                        json.dump(
                            decisions,
                            decision_file,
                            indent=4
                        )

                    st.success(
                        f"Decision recorded: {decision}"
                    )

                    st.warning(
                        "No infrastructure changes were executed. "
                        "Human approval only records the decision."
                    )

else:

    st.warning(
        "Approval package not found. Run the investigation first."
    )


# ------------------------------------------------
# SYSTEM SAFETY
# ------------------------------------------------

st.divider()

st.header("🔐 SYSTEM SAFETY")

st.success("System Access: READ-ONLY")

st.success("Automatic Remediation: DISABLED")

st.success("Human Approval Gate: ENABLED")

st.caption(
    "SentinelAI generates recommendations only. "
    "It does not execute infrastructure changes."
)