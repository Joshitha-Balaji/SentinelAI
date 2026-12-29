import pandas as pd
import json
import os
from datetime import datetime, timezone
from uuid import uuid4


def generate_approval_package():

    print("\n========== SENTINELAI APPROVAL PACKAGE GENERATOR ==========")

    input_path = "reports/remediation_recommendations.csv"

    if not os.path.exists(input_path):
        raise FileNotFoundError(
            "Remediation recommendations not found."
        )

    df = pd.read_csv(input_path)

    required_columns = [
        "server",
        "failure_class",
        "root_cause",
        "diagnosis_status",
        "supporting_evidence",
        "confidence_score",
        "recommended_remediation",
        "risk_assessment",
        "impacted_components",
        "validation_plan",
        "rollback_plan",
        "proposed_change",
        "proposed_status",
        "approval_status",
        "human_approval_required",
        "automatic_execution",
        "system_access"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    incidents = []

    for _, row in df.iterrows():

        incident = {

            "server": str(row["server"]),

            "failure_class": str(row["failure_class"]),

            "root_cause": str(row["root_cause"]),

            "diagnosis_status": str(row["diagnosis_status"]),

            "supporting_evidence": str(row["supporting_evidence"]),

            "confidence_score": float(row["confidence_score"]),

            "recommended_remediation": str(
                row["recommended_remediation"]
            ),

            "risk_assessment": str(row["risk_assessment"]),

            # Keep both names for compatibility.
            "impacted_components": str(row["impacted_components"]),

            "impact_analysis": str(row["impacted_components"]),

            "validation_plan": str(row["validation_plan"]),

            "rollback_plan": str(row["rollback_plan"]),

            "proposed_change": str(row["proposed_change"]),

            "proposed_status": "NOT_APPLIED",

            "approval_status": "PENDING_HUMAN_APPROVAL",

            "human_approval_required": True,

            "human_decision_required": True,

            "automatic_execution": False,

            "system_access": "READ-ONLY"

        }

        incidents.append(incident)

    package = {

        "schema_version": "1.1",

        "package_id": str(uuid4()),

        "generated_at_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "platform": "SentinelAI",

        "package_status": "AWAITING_HUMAN_APPROVAL",

        "approval_gate": {

            "required": True,

            "decision_options": [
                "APPROVE",
                "REJECT",
                "REQUEST_MORE_INVESTIGATION"
            ],

            "automatic_execution": False,

            "human_decision_required": True

        },

        "system_access": "READ-ONLY",

        "automatic_execution": False,

        "total_incidents": len(incidents),

        "incidents": incidents

    }

    os.makedirs("reports", exist_ok=True)

    output_path = "reports/approval_package.json"

    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(
            package,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nAPPROVAL PACKAGE GENERATED SUCCESSFULLY")

    print("Total incidents:", len(incidents))

    print("Package status:", package["package_status"])

    print("Human approval required: YES")

    print("Automatic execution: DISABLED")

    print("System access: READ-ONLY")

    print("Output:", output_path)

    return package


if __name__ == "__main__":

    generate_approval_package()