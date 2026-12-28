# 🛡️ SentinelAI

### An Agentic AI-Powered Incident Intelligence, Root Cause Analysis and Remediation Advisory Platform

**Detect. Investigate. Diagnose. Recommend. Approve.**

## 1. Overview

SentinelAI is an AI-powered incident detection and root cause diagnosis prototype designed to identify abnormal behaviour in cloud infrastructure.

It analyses server monitoring metrics, detects anomalies using Machine Learning, investigates affected servers, and generates evidence-based probable root cause reports with confidence scores.

The system operates in **READ-ONLY mode**, ensuring that it investigates infrastructure without modifying configurations or executing corrective actions.

## 2. Problem Statement

Modern cloud infrastructure generates large amounts of operational data. Identifying abnormal signals and investigating their root causes manually can be time-consuming.

SentinelAI aims to automate the initial investigation process through an agent-based workflow.

## 3. Proposed Solution

SentinelAI uses multiple cooperating components:

1. **Data Generator:** Generates simulated cloud server monitoring data.
2. **Monitoring Agent:** Observes server metrics and identifies threshold violations.
3. **Anomaly Detection Agent:** Uses Isolation Forest to identify unusual patterns.
4. **Investigation Agent:** Examines affected servers and collects supporting evidence.
5. **Root Cause Analyzer:** Identifies probable causes and assigns rule-based confidence scores.
6. **Dashboard:** Displays monitoring information and diagnosis reports.

## 4. System Architecture

```text
Server Metrics
      |
      v
Monitoring Agent
      |
      v
Anomaly Detection Agent
      |
      v
Investigation Agent
      |
      v
Root Cause Analyzer
      |
      v
Confidence Scoring
      |
      v
Evidence-Based Report
      |
      v
Streamlit Dashboard
```

## 5. Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Isolation Forest
- Streamlit
- Plotly
- CSV

## 6. Key Features

- Server metric monitoring.
- Machine learning-based anomaly detection.
- CPU and memory analysis.
- Network and disk monitoring.
- Temperature monitoring.
- Automated investigation.
- Probable root cause identification.
- Supporting evidence generation.
- Confidence scoring.
- Interactive monitoring dashboard.
- Read-only investigation workflow.

## 7. Dataset

The prototype uses simulated server metrics containing:

- CPU usage
- Memory usage
- Network usage
- Disk usage
- Temperature
- Timestamp
- Server identification

Five simulated servers are monitored using 500 records.

Artificial abnormal signals are introduced to test detection and investigation capabilities.

## 8. Installation

Clone the repository:

```bash
git clone https://github.com/Joshitha-Balaji/SentinelAI.git
```

Navigate into the project:

```bash
cd SentinelAI
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the complete workflow:

```bash
python src/main.py
```

Launch the dashboard:

```bash
streamlit run dashboard/app.py
```

## 9. Read-Only Safety

SentinelAI is designed for investigation and diagnosis only.

It does not:

- Restart servers.
- Modify infrastructure configurations.
- Delete data.
- Execute corrective actions.
- Change server settings.

All analysis is performed using available monitoring data.

## 10. Current Limitations

- Uses simulated rather than production infrastructure data.
- Anomaly detection and root cause diagnosis are prototype implementations.
- Confidence scores are rule-based and are not calibrated probabilities.
- Independent causal verification is not yet implemented.

## 11. Future Enhancements

- Integration with real-time monitoring platforms.
- Application log analysis.
- Advanced multi-agent investigation.
- More sophisticated root cause correlation.
- Explainable AI-based diagnosis.
- Historical incident analysis.

## 12. Project Objective

To demonstrate how an agentic AI workflow can observe abnormal signals, investigate infrastructure metrics, and produce evidence-supported probable root cause diagnoses while maintaining read-only access.

---

**Developed for:** Level 1 – Detection and Root Cause Diagnosis

**Project:** SentinelAI
