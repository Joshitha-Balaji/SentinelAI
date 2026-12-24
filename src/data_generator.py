import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_server_data():

    np.random.seed(42)

    servers = ["Server_01", "Server_02", "Server_03",
               "Server_04", "Server_05"]

    records = []

    start_time = datetime.now()

    for server in servers:

        for i in range(100):

            cpu = np.random.uniform(20, 65)
            memory = np.random.uniform(30, 70)
            network = np.random.uniform(10, 60)
            disk = np.random.uniform(20, 75)
            temperature = np.random.uniform(35, 65)

            # Inject abnormal signals
            if server == "Server_02" and i > 85:
                cpu = np.random.uniform(90, 100)

            if server == "Server_03" and i > 85:
                memory = np.random.uniform(90, 100)

            if server == "Server_05" and i > 85:
                temperature = np.random.uniform(85, 100)

            records.append({
                "timestamp": start_time + timedelta(minutes=i),
                "server": server,
                "cpu_usage": round(cpu, 2),
                "memory_usage": round(memory, 2),
                "network_usage": round(network, 2),
                "disk_usage": round(disk, 2),
                "temperature": round(temperature, 2)
            })

    df = pd.DataFrame(records)

    os.makedirs("dataset", exist_ok=True)

    df.to_csv("dataset/server_metrics.csv", index=False)

    print("SERVER DATA GENERATED SUCCESSFULLY!")
    print("Total records:", len(df))
    print(df.tail(10))

    return df


if __name__ == "__main__":
    generate_server_data()