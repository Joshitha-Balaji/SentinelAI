import pandas as pd
import os


def generate_remediation():

    print("\n========== SENTINELAI REMEDIATION AGENT ==========")

    rca_path = "reports/root_cause_report.csv"

    if not os.path.exists(rca_path):
        raise FileNotFoundError("Root cause report not found.")

    rca = pd.read_csv(rca_path)

    required_columns = [
        "server",
        "failure_class",
        "probable_root_cause",
        "supporting_evidence",
        "confidence_score",
        "diagnosis_status"
    ]

    for column in required_columns:
        if column not in rca.columns:
            raise ValueError(f"Missing RCA column: {column}")

    results = []

    for _, row in rca.iterrows():

        server = row["server"]
        failure_class = row["failure_class"]
        cause = str(row["probable_root_cause"])
        evidence = str(row["supporting_evidence"])
        confidence = float(row["confidence_score"])
        diagnosis_status = row["diagnosis_status"]

        cause_upper = cause.upper()

        recommendations = []
        risks = []
        impacts = []
        validation = []
        rollback = []

        # CPU overload
        if "CPU OVERLOAD" in cause_upper:

            recommendations.append(
                "Investigate CPU-intensive processes and inefficient "
                "workloads. Evaluate resource allocation before proposing "
                "any configuration change."
            )

            risks.append(
                "Resource allocation changes may increase infrastructure "
                "costs or affect application performance."
            )

            impacts.append(
                "Applications, background processes and services "
                "running on the affected server."
            )

            validation.append(
                "Compare CPU utilization, process activity and application "
                "response times against the baseline."
            )

            rollback.append(
                "Document the existing resource configuration and prepare "
                "a procedure to restore it if an approved change causes "
                "performance degradation."
            )

        # Memory pressure
        elif "MEMORY PRESSURE" in cause_upper:

            recommendations.append(
                "Investigate memory-intensive processes, possible memory "
                "leaks and application memory allocation."
            )

            risks.append(
                "Application changes or service restarts may interrupt "
                "active sessions and ongoing workloads."
            )

            impacts.append(
                "Applications and services dependent on the affected "
                "server memory."
            )

            validation.append(
                "Monitor memory utilization, memory consumption trends "
                "and application stability."
            )

            rollback.append(
                "Document the existing application and memory configuration "
                "and prepare a restoration procedure."
            )

        # Network congestion
        elif "NETWORK CONGESTION" in cause_upper:

            recommendations.append(
                "Inspect network traffic patterns, bandwidth consumption, "
                "latency and possible connectivity bottlenecks."
            )

            risks.append(
                "Network configuration changes may interrupt connectivity "
                "or affect dependent services."
            )

            impacts.append(
                "Applications and services communicating through "
                "the affected network."
            )

            validation.append(
                "Measure network latency, packet loss, connectivity "
                "and bandwidth utilization."
            )

            rollback.append(
                "Document existing network settings and prepare to "
                "restore them if an approved change affects connectivity."
            )

        # Disk capacity pressure
        elif "DISK CAPACITY PRESSURE" in cause_upper:

            recommendations.append(
                "Investigate disk consumption, temporary files and "
                "storage utilization. Identify safe cleanup opportunities."
            )

            risks.append(
                "Incorrect file cleanup may cause accidental data loss "
                "or application failures."
            )

            impacts.append(
                "Applications, databases and services using the affected "
                "storage."
            )

            validation.append(
                "Check available disk space, storage utilization and "
                "application read/write operations."
            )

            rollback.append(
                "Verify backups and document affected files before any "
                "approved cleanup operation."
            )

        # Thermal condition
        elif "THERMAL CONDITION" in cause_upper:

            recommendations.append(
                "Inspect cooling systems, ventilation, hardware health "
                "and temperature monitoring."
            )

            risks.append(
                "Hardware or cooling interventions may require downtime "
                "and affect dependent services."
            )

            impacts.append(
                "Affected server hardware and applications dependent "
                "on that server."
            )

            validation.append(
                "Monitor hardware temperature and verify stable "
                "operating conditions."
            )

            rollback.append(
                "Document the existing hardware configuration and prepare "
                "a recovery procedure before an approved intervention."
            )

        # Generic fallback
        else:

            recommendations.append(
                "Collect system logs, execution history, configuration "
                "history and deployment information. Investigate the "
                "multivariate anomaly before suggesting a specific fix."
            )

            risks.append(
                "Applying an unsupported remediation may introduce "
                "additional failures or affect healthy components."
            )

            impacts.append(
                "The affected server. Dependent component impact "
                "cannot yet be established."
            )

            validation.append(
                "Collect additional evidence, establish normal operating "
                "baselines and verify the suspected cause before "
                "considering a change."
            )

            rollback.append(
                "No implementation is proposed at this stage. Define "
                "a recovery procedure only after the proposed change "
                "and its affected components are identified."
            )

        # Additional investigation for uncertain diagnoses
        if confidence < 60 or "UNCLASSIFIED" in cause_upper:

            recommendations.append(
                "Further investigation is required before selecting "
                "a specific remediation."
            )

        # Explicit human approval and safety boundary
        results.append({

            "server": server,

            "failure_class": failure_class,

            "root_cause": cause,

            "diagnosis_status": diagnosis_status,

            "supporting_evidence": evidence,

            "confidence_score": confidence,

            "recommended_remediation": " ".join(recommendations),

            "risk_assessment": " ".join(risks),

            "impacted_components": " ".join(impacts),

            "validation_plan": " ".join(validation),

            "rollback_plan": " ".join(rollback),

            "proposed_change": "ADVISORY_ONLY_NOT_IMPLEMENTED",

            "proposed_status": "NOT_APPLIED",

            "approval_status": "PENDING_HUMAN_APPROVAL",

            "human_approval_required": True,

            "automatic_execution": False,

            "system_access": "READ-ONLY"

        })

    result = pd.DataFrame(results)

    os.makedirs("reports", exist_ok=True)

    result.to_csv(
        "reports/remediation_recommendations.csv",
        index=False
    )

    print("\nREMEDIATION RECOMMENDATIONS GENERATED")

    for _, row in result.iterrows():

        print("\nServer:", row["server"])

        print("Failure Class:", row["failure_class"])

        print("Root Cause:", row["root_cause"])

        print("Evidence:", row["supporting_evidence"])

        print("Confidence:", str(row["confidence_score"]) + "%")

        print("Recommendation:", row["recommended_remediation"])

        print("Risk:", row["risk_assessment"])

        print("Impacted Components:", row["impacted_components"])

        print("Validation:", row["validation_plan"])

        print("Rollback:", row["rollback_plan"])

        print("Proposed Status:", row["proposed_status"])

        print("Human Approval:", row["approval_status"])

        print("Automatic Execution:", row["automatic_execution"])

    print("\nRemediation report saved successfully.")

    return result


if __name__ == "__main__":

    generate_remediation()