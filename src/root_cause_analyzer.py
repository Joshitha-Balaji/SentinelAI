import pandas as pd
import os

def diagnose_root_causes():

    print("\n========== SENTINELAI ROOT CAUSE ANALYZER ==========")

    df = pd.read_csv("reports/investigation_results.csv")

    diagnoses = []

    for _, row in df.iterrows():

        cpu = row["cpu_usage"]
        memory = row["memory_usage"]
        network = row["network_usage"]
        disk = row["disk_usage"]
        temperature = row["temperature"]

        causes = []
        evidence = []
        confidence = 0

        if cpu > 85:
            causes.append("CPU OVERLOAD")
            evidence.append(f"CPU usage reached {cpu}%")
            confidence = max(confidence, 90)

        if memory > 85:
            causes.append("MEMORY PRESSURE")
            evidence.append(f"Memory usage reached {memory}%")
            confidence = max(confidence, 90)

        if network > 85:
            causes.append("NETWORK CONGESTION")
            evidence.append(f"Network usage reached {network}%")
            confidence = max(confidence, 85)

        if disk > 90:
            causes.append("DISK CAPACITY PRESSURE")
            evidence.append(f"Disk usage reached {disk}%")
            confidence = max(confidence, 90)

        if temperature > 80:
            causes.append("ABNORMAL THERMAL CONDITION")
            evidence.append(f"Temperature reached {temperature}")
            confidence = max(confidence, 90)

        if not causes:
            causes.append("UNKNOWN MULTIVARIATE ANOMALY")
            evidence.append(
                "Machine learning detected unusual combined metrics."
            )
            confidence = 40

        diagnoses.append({

            "server": row["server"],

            "probable_root_cause": ", ".join(causes),

            "supporting_evidence": " | ".join(evidence),

            "confidence_score": confidence,

            "system_access": "READ-ONLY",

            "recommendation": "Investigate the affected server and "
                              "review its operational metrics."

        })

    result = pd.DataFrame(diagnoses)

    os.makedirs("reports", exist_ok=True)

    result.to_csv(
        "reports/root_cause_report.csv",
        index=False
    )

    print("\nROOT CAUSE DIAGNOSIS COMPLETED")

    for _, row in result.iterrows():

        print("\nServer:", row["server"])
        print("Probable Cause:", row["probable_root_cause"])
        print("Evidence:", row["supporting_evidence"])
        print("Confidence:", str(row["confidence_score"]) + "%")
        print("Access:", row["system_access"])

    print("\nDiagnosis report generated successfully!")

    return result


if __name__ == "__main__":
    diagnose_root_causes()