import pandas as pd
import os
import time
from sklearn.ensemble import IsolationForest

INPUT_FILE = "dataset/live_server_metrics.csv"
OUTPUT_FILE = "reports/live_anomaly_results.csv"


def detect_live_anomalies():

    print("\n========== SENTINELAI LIVE AI DETECTION ==========")

    os.makedirs("reports", exist_ok=True)

    last_timestamp = None

    while True:
        try:
            if not os.path.exists(INPUT_FILE):
                print("Waiting for live monitoring data...")
                time.sleep(5)
                continue

            df = pd.read_csv(INPUT_FILE)

            if len(df) < 21:
                print(f"Collecting data: {len(df)}/21 records")
                time.sleep(5)
                continue

            df = df.dropna(
                subset=["cpu_usage", "memory_usage", "disk_usage"]
            )

            features = [
                "cpu_usage",
                "memory_usage",
                "disk_usage"
            ]

            if len(df) < 21:
                time.sleep(5)
                continue

            latest = df.iloc[-1]

            if latest["timestamp"] == last_timestamp:
                time.sleep(5)
                continue

            # Train using previous observations only.
            training_data = df[features].iloc[-101:-1]

            model = IsolationForest(
                contamination=0.08,
                random_state=42,
                n_estimators=150
            )

            model.fit(training_data)

            latest_data = df[features].iloc[[-1]]

            prediction = model.predict(latest_data)[0]

            status = "ANOMALY" if prediction == -1 else "NORMAL"

            result = latest.to_dict()
            result["anomaly_status"] = status
            result["detection_method"] = "IsolationForest"

            output = pd.DataFrame([result])

            output.to_csv(
                OUTPUT_FILE,
                mode="a",
                header=not os.path.exists(OUTPUT_FILE),
                index=False
            )

            print("\nLIVE DETECTION RESULT")
            print("Timestamp:", latest["timestamp"])
            print("CPU:", latest["cpu_usage"], "%")
            print("RAM:", latest["memory_usage"], "%")
            print("Disk:", latest["disk_usage"], "%")
            print("Status:", status)

            last_timestamp = latest["timestamp"]

        except Exception as error:
            print("Detection error:", error)

        time.sleep(5)


if __name__ == "__main__":
    detect_live_anomalies()