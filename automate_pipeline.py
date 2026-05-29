import time
import subprocess
from datetime import datetime

# Define the interval (e.g., run every 60 seconds for testing)
# In production, change this to 86400 seconds for a daily run
INTERVAL_SECONDS = 60

print(f"Starting pipeline orchestrator. Running every {INTERVAL_SECONDS} seconds...")

while True:
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{current_time}] Triggering Data Pipeline Execution...")

    try:
        # Run the ingestion script
        print("-> Running: fetch_and_load.py")
        subprocess.run(["python", "fetch_and_load.py"], check=True)

        # Run the calculation script
        print("-> Running: calculate_profit.py")
        subprocess.run(["python", "calculate_profit.py"], check=True)

        print(f"[{current_time}] Execution cycle complete. Sleeping for {INTERVAL_SECONDS} seconds...")

    except subprocess.CalledProcessError as e:
        print(f"CRITICAL ERROR: Pipeline failed during execution: {e}")

    # Wait for the next interval
    time.sleep(INTERVAL_SECONDS)