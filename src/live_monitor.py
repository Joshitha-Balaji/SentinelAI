import psutil
import csv
import time
import os
from datetime import datetime

OUTPUT_FILE = "dataset/live_server_metrics.csv"

def collect_live_metrics():
    # CPU usage
    cpu = psutil.cpu_percent(interval=1)

    # Memory usage
    memory = psutil.virtual_memory().percent

    # Disk usage
    disk = psutil.disk_usage("C:\\").percent

    # Network activity
    network = psutil.net_io_counters()

    return {
        "timestamp": datetime.now().isoformat(),
        "server": "Local_Windows_Server",
        "cpu_usage": cpu,
        "memory_usage": memory,
        "network_sent_bytes": network.bytes_sent,
        "network_received_bytes": network.bytes_recv,
        "disk_usage": disk
    }


def start_live_monitoring():
    os.makedirs("dataset", exist_ok=True)

    file_exists = os.path.exists(OUTPUT_FILE)

    print("\n========== SENTINELAI LIVE MONITORING ==========")
    print("Monitoring your Windows laptop...")
    print("Press CTRL+C to stop.\n")

    try:
        with open(OUTPUT_FILE, "a", newline="") as file:
            fieldnames = [
                "timestamp",
                "server",
                "cpu_usage",
                "memory_usage",
                "network_sent_bytes",
                "network_received_bytes",
                "disk_usage"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not file_exists or os.path.getsize(OUTPUT_FILE) == 0:
                writer.writeheader()

            while True:
                metrics = collect_live_metrics()
                writer.writerow(metrics)
                file.flush()

                print(
                    f"Time: {metrics['timestamp']} | "
                    f"CPU: {metrics['cpu_usage']}% | "
                    f"RAM: {metrics['memory_usage']}% | "
                    f"Disk: {metrics['disk_usage']}%"
                )

                time.sleep(3)

    except KeyboardInterrupt:
        print("\nLive monitoring stopped.")


if __name__ == "__main__":
    start_live_monitoring()