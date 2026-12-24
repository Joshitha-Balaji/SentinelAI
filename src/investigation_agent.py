import pandas as pd
import os

def investigate_servers():

    print("\n========== SENTINELAI INVESTIGATION AGENT ==========")

    data = pd.read_csv("dataset/server_metrics.csv")
    anomalies = pd.read_csv("reports/anomaly_results.csv")

    investigations = []

    for server in anomalies["server"].unique():

        server_data = data[data["server"] == server]
        abnormal_data = anomalies[anomalies["server"] == server]

        latest = abnormal_data.iloc[-1]

        # Calculate normal operating averages
        baseline = server_data[
            server_data["timestamp"] < latest["timestamp"]
        ].tail(70)

        if baseline.empty:
            baseline = server_data.head(70)

        cpu_avg = baseline["cpu_usage"].mean()
        memory_avg = baseline["memory_usage"].mean()
        network_avg = baseline["network_usage"].mean()
        disk_avg = baseline["disk_usage"].mean()
        temp_avg = baseline["temperature"].mean()

        evidence = []

        if latest["cpu_usage"] > cpu_avg * 1.5:
            evidence.append(
                f"CPU increased from {cpu_avg:.2f}% "
                f"to {latest['cpu_usage']:.2f}%"
            )

        if latest["memory_usage"] > memory_avg * 1.5:
            evidence.append(
                f"Memory increased from {memory_avg:.2f}% "
                f"to {latest['memory_usage']:.2f}%"
            )

        if latest["network_usage"] > network_avg * 1.5:
            evidence.append(
                f"Network increased from {network_avg:.2f}% "
                f"to {latest['network_usage']:.2f}%"
            )

        if latest["disk_usage"] > disk_avg * 1.5:
            evidence.append(
                f"Disk usage increased from {disk_avg:.2f}% "
                f"to {latest['disk_usage']:.2f}%"
            )

        if latest["temperature"] > temp_avg * 1.5:
            evidence.append(
                f"Temperature increased from {temp_avg:.2f} "
                f"to {latest['temperature']:.2f}"
            )

        if not evidence:
            evidence.append(
                "Unusual multivariate server behaviour detected "
                "by Isolation Forest; no individual metric exceeded "
                "the investigation threshold."
            )

        investigations.append({
            "server": server,
            "investigated_records": len(abnormal_data),
            "cpu_usage": latest["cpu_usage"],
            "memory_usage": latest["memory_usage"],
            "network_usage": latest["network_usage"],
            "disk_usage": latest["disk_usage"],
            "temperature": latest["temperature"],
            "evidence": " | ".join(evidence)
        })

    result = pd.DataFrame(investigations)

    os.makedirs("reports", exist_ok=True)

    result.to_csv(
        "reports/investigation_results.csv",
        index=False
    )

    print("\nINVESTIGATION COMPLETED")

    for _, row in result.iterrows():

        print("\nAffected Server:", row["server"])
        print("Supporting Evidence:", row["evidence"])

    print("\nInvestigation report saved successfully!")

    return result


if __name__ == "__main__":
    investigate_servers()