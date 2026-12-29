import pandas as pd
import os


def diagnose_root_causes():

    print("\n========== SENTINELAI ROOT CAUSE ANALYZER ==========")

    df = pd.read_csv("reports/investigation_results.csv")

    diagnoses = []

    for _, row in df.iterrows():

        cpu = float(row["cpu_usage"])
        memory = float(row["memory_usage"])
        network = float(row["network_usage"])
        disk = float(row["disk_usage"])
        temperature = float(row["temperature"])

        causes = []
        evidence = []
        recommendations = []

        # Detect suspicious metric conditions.
        if cpu > 85:
            causes.append("POSSIBLE CPU OVERLOAD")
            evidence.append(f"CPU usage reached {cpu:.2f}%")
            recommendations.append(
                "Review CPU-intensive processes and server workload."
            )

        if memory > 85:
            causes.append("POSSIBLE MEMORY PRESSURE")
            evidence.append(f"Memory usage reached {memory:.2f}%")
            recommendations.append(
                "Review memory-consuming processes and memory utilization."
            )

        if network > 85:
            causes.append("POSSIBLE NETWORK CONGESTION")
            evidence.append(f"Network usage reached {network:.2f}%")
            recommendations.append(
                "Review network traffic and connectivity."
            )

        if disk > 90:
            causes.append("POSSIBLE DISK CAPACITY PRESSURE")
            evidence.append(f"Disk usage reached {disk:.2f}%")
            recommendations.append(
                "Review disk utilization and storage consumption."
            )

        if temperature > 80:
            causes.append("POSSIBLE ABNORMAL THERMAL CONDITION")
            evidence.append(f"Temperature reached {temperature:.2f}")
            recommendations.append(
                "Review thermal conditions and cooling system health."
            )

        # Generic fallback for multivariate anomalies.
        if not causes:

            causes.append("UNCLASSIFIED MULTIVARIATE ANOMALY")

            evidence.append(
                "Isolation Forest detected unusual combined server "
                "metrics, but no individual RCA threshold was exceeded."
            )

            recommendations.append(
                "Collect system logs, execution history and configuration "
                "history before determining the root cause."
            )

        # Confidence represents heuristic evidence strength,
        # NOT a statistically calibrated probability.
        if len(evidence) >= 2 and causes[0] != "UNCLASSIFIED MULTIVARIATE ANOMALY":
            confidence = 70
            confidence_basis = (
                "Multiple abnormal metric signals detected. "
                "Causal relationship is not yet verified."
            )

        elif causes[0] != "UNCLASSIFIED MULTIVARIATE ANOMALY":
            confidence = 60
            confidence_basis = (
                "One metric crossed its investigation threshold. "
                "Additional evidence is required to confirm the cause."
            )

        else:
            confidence = 30
            confidence_basis = (
                "Anomaly detected by machine learning, but the available "
                "metrics do not identify a specific cause."
            )

        diagnoses.append({

            "server": row["server"],

            "failure_class": row["failure_class"],

            "probable_root_cause": ", ".join(causes),

            "diagnosis_status": "HYPOTHESIS_REQUIRES_VERIFICATION",

            "supporting_evidence": " | ".join(evidence),

            "confidence_score": confidence,

            "confidence_basis": confidence_basis,

            "missing_evidence": (
                "System logs, execution history, configuration changes, "
                "deployment history and related component health data."
            ),

            "recommendation": " ".join(recommendations),

            "system_access": "READ-ONLY",

            "automatic_execution": False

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

        print("Failure Class:", row["failure_class"])

        print("Probable Cause:", row["probable_root_cause"])

        print("Diagnosis Status:", row["diagnosis_status"])

        print("Evidence:", row["supporting_evidence"])

        print("Confidence Score:", str(row["confidence_score"]) + "%")

        print("Confidence Explanation:", row["confidence_basis"])

        print("Missing Evidence:", row["missing_evidence"])

        print("Access:", row["system_access"])

    print("\nDiagnosis report generated successfully!")

    return result


if __name__ == "__main__":
    diagnose_root_causes()