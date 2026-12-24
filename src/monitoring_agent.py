import pandas as pd
import os

def monitor_servers():

    file_path = "dataset/server_metrics.csv"

    if not os.path.exists(file_path):
        print("ERROR: Server dataset not found!")
        return None

    df = pd.read_csv(file_path)

    print("\n========== SENTINELAI MONITORING AGENT ==========")

    alerts = []

    for _, row in df.iterrows():

        issues = []

        if row["cpu_usage"] > 85:
            issues.append("High CPU Usage")

        if row["memory_usage"] > 85:
            issues.append("High Memory Usage")

        if row["temperature"] > 80:
            issues.append("High Temperature")

        if row["disk_usage"] > 90:
            issues.append("High Disk Usage")

        if issues:

            alerts.append({
                "timestamp": row["timestamp"],
                "server": row["server"],
                "issues": ", ".join(issues),
                "cpu_usage": row["cpu_usage"],
                "memory_usage": row["memory_usage"],
                "temperature": row["temperature"]
            })

    alert_df = pd.DataFrame(alerts)

    os.makedirs("reports", exist_ok=True)

    alert_df.to_csv(
        "reports/monitoring_alerts.csv",
        index=False
    )

    print("\nMONITORING COMPLETED")
    print("Total records monitored:", len(df))
    print("Abnormal signals detected:", len(alert_df))

    if not alert_df.empty:
        print("\nDETECTED ALERTS:")
        print(alert_df.groupby("server").size())

    return alert_df


if __name__ == "__main__":
    monitor_servers()