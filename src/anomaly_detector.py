import pandas as pd
import os
from sklearn.ensemble import IsolationForest

def detect_anomalies():

    print("\n========== SENTINELAI AI DETECTION AGENT ==========")

    df = pd.read_csv("dataset/server_metrics.csv")

    features = [
        "cpu_usage",
        "memory_usage",
        "network_usage",
        "disk_usage",
        "temperature"
    ]

    model = IsolationForest(
        contamination=0.08,
        random_state=42,
        n_estimators=150
    )

    df["anomaly_prediction"] = model.fit_predict(df[features])

    df["anomaly_status"] = df["anomaly_prediction"].map({
        1: "NORMAL",
        -1: "ANOMALY"
    })

    anomalies = df[df["anomaly_status"] == "ANOMALY"].copy()

    os.makedirs("reports", exist_ok=True)

    anomalies.to_csv(
        "reports/anomaly_results.csv",
        index=False
    )

    print("\nAI ANALYSIS COMPLETED")

    print("Total records:", len(df))
    print("Anomalies identified:", len(anomalies))

    print("\nSERVER-WISE ANOMALIES:")

    print(
        anomalies.groupby("server").size()
    )

    print("\nANOMALY DETAILS:")

    print(
        anomalies[
            ["server", "cpu_usage", "memory_usage",
             "temperature", "anomaly_status"]
        ].tail(10)
    )

    return anomalies


if __name__ == "__main__":
    detect_anomalies()