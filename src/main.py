from data_generator import generate_server_data
from monitoring_agent import monitor_servers
from anomaly_detector import detect_anomalies
from investigation_agent import investigate_servers
from root_cause_analyzer import diagnose_root_causes

def run_sentinelai():

    print("\n======================================")
    print("       SENTINELAI INTELLIGENCE")
    print("======================================")

    print("\n[1] GENERATING SERVER DATA")
    generate_server_data()

    print("\n[2] MONITORING SERVER ACTIVITY")
    monitor_servers()

    print("\n[3] DETECTING ANOMALIES")
    detect_anomalies()

    print("\n[4] INVESTIGATING ABNORMAL SIGNALS")
    investigate_servers()

    print("\n[5] DIAGNOSING ROOT CAUSES")
    diagnose_root_causes()

    print("\n======================================")
    print("       ANALYSIS COMPLETED")
    print("       ACCESS MODE: READ-ONLY")
    print("======================================")

if __name__ == "__main__":
    run_sentinelai()