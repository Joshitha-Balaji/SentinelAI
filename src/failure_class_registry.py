FAILURE_CLASSES = {

    "DATA_PIPELINE_FAILURE": {
        "description": "Failures in data ingestion, processing or orchestration.",
        "evidence_required": [
            "pipeline_execution_logs",
            "task_status",
            "execution_history",
            "data_arrival_time"
        ],
        "investigation_questions": [
            "Did the pipeline execution fail?",
            "Which pipeline stage failed?",
            "Are upstream dependencies available?",
            "Was there a recent configuration change?"
        ]
    },

    "SCHEMA_DATA_CONTRACT_CHANGE": {
        "description": "Unexpected changes in schemas or data contracts.",
        "evidence_required": [
            "current_schema",
            "previous_schema",
            "schema_validation_logs",
            "data_contract"
        ],
        "investigation_questions": [
            "Did the schema change?",
            "Are required columns missing?",
            "Are data types compatible?",
            "Which downstream consumers are affected?"
        ]
    },

    "SQL_TRANSFORMATION_ERROR": {
        "description": "SQL query or data transformation failures.",
        "evidence_required": [
            "sql_error_logs",
            "query_history",
            "transformation_code",
            "execution_metadata"
        ],
        "investigation_questions": [
            "Did the SQL query fail?",
            "Did a transformation change recently?",
            "Are referenced tables and columns available?",
            "Are there data type mismatches?"
        ]
    },

    "GCP_SERVICE_FAILURE": {
        "description": "Cloud service degradation or misconfiguration.",
        "evidence_required": [
            "cloud_service_logs",
            "service_health",
            "configuration_history",
            "deployment_history"
        ],
        "investigation_questions": [
            "Is the cloud service healthy?",
            "Did its configuration change?",
            "Are service dependencies available?",
            "Are resource limits being exceeded?"
        ]
    },

    "AUTHENTICATION_PERMISSION_CONNECTIVITY": {
        "description": "Authentication, authorization or connectivity failures.",
        "evidence_required": [
            "authentication_logs",
            "permission_errors",
            "connectivity_logs",
            "access_configuration"
        ],
        "investigation_questions": [
            "Are authentication requests failing?",
            "Did permissions change?",
            "Is the required service reachable?",
            "Are credentials expired?"
        ]
    },

    "INFRASTRUCTURE_CONFIGURATION_CHANGE": {
        "description": "Infrastructure or configuration-related failures.",
        "evidence_required": [
            "infrastructure_metrics",
            "configuration_history",
            "deployment_history",
            "system_logs"
        ],
        "investigation_questions": [
            "Was infrastructure modified?",
            "Did resource utilisation change?",
            "Was a configuration recently updated?",
            "Which components are affected?"
        ]
    },

    "API_RATE_LIMIT_DEPENDENCY_FAILURE": {
        "description": "API errors, rate limits or dependency failures.",
        "evidence_required": [
            "api_response_logs",
            "http_status_codes",
            "request_history",
            "dependency_health"
        ],
        "investigation_questions": [
            "Are API requests failing?",
            "Are rate limits being exceeded?",
            "Is an external dependency unavailable?",
            "Did response latency increase?"
        ]
    },

    "DATA_QUALITY_SOURCE_FAILURE": {
        "description": "Invalid, incomplete or unexpected source data.",
        "evidence_required": [
            "source_data_samples",
            "validation_results",
            "data_quality_metrics",
            "ingestion_history"
        ],
        "investigation_questions": [
            "Are records missing or duplicated?",
            "Are unexpected null values present?",
            "Did source data formats change?",
            "Did data quality deteriorate?"
        ]
    },

    "APPLICATION_FRAMEWORK_CODE_DEFECT": {
        "description": "Application or framework-level defects.",
        "evidence_required": [
            "application_logs",
            "stack_traces",
            "source_code_changes",
            "execution_history"
        ],
        "investigation_questions": [
            "Is the application throwing exceptions?",
            "Was code recently modified?",
            "Are dependencies compatible?",
            "Can the failure be reproduced?"
        ]
    }
}


def get_failure_playbook(failure_class):

    return FAILURE_CLASSES.get(
        failure_class,
        {
            "description": "Unknown or unclassified failure.",
            "evidence_required": [
                "system_logs",
                "execution_history",
                "configuration_history",
                "relevant_metrics"
            ],
            "investigation_questions": [
                "What abnormal behaviour was observed?",
                "When did the problem begin?",
                "Which components are affected?",
                "What additional evidence is required?"
            ]
        }
    )


def list_failure_classes():

    return list(FAILURE_CLASSES.keys())


if __name__ == "__main__":

    print("SENTINELAI FAILURE CLASS REGISTRY")

    for index, failure in enumerate(
        list_failure_classes(), start=1
    ):
        print(f"{index}. {failure}")

    print("\nTotal failure classes:", len(FAILURE_CLASSES))

    print("\nGeneric fallback:", "ENABLED")