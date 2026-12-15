
import psutil
import logging
from datetime import datetime

# System health thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80
PROCESS_THRESHOLD = 300

# Configure logging
logging.basicConfig(
    filename="system_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def check_system_health():
    print("\n===== SYSTEM HEALTH MONITOR =====")
    print("Time:", datetime.now())

    alerts = []

    # Check CPU usage
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_usage}%")

    if cpu_usage > CPU_THRESHOLD:
        alerts.append(f"High CPU usage: {cpu_usage}%")

    # Check memory usage
    memory_usage = psutil.virtual_memory().percent
    print(f"Memory Usage: {memory_usage}%")

    if memory_usage > MEMORY_THRESHOLD:
        alerts.append(f"High memory usage: {memory_usage}%")

    # Check disk usage
    disk_usage = psutil.disk_usage("/").percent
    print(f"Disk Usage: {disk_usage}%")

    if disk_usage > DISK_THRESHOLD:
        alerts.append(f"High disk usage: {disk_usage}%")

    # Check running processes
    process_count = len(psutil.pids())
    print(f"Running Processes: {process_count}")

    if process_count > PROCESS_THRESHOLD:
        alerts.append(f"High process count: {process_count}")

    # Display alerts
    if alerts:
        for alert in alerts:
            print("ALERT:", alert)
            logging.warning(alert)
    else:
        print("System Status: HEALTHY")
        logging.info("System Status: HEALTHY")


if __name__ == "__main__":
    check_system_health()
