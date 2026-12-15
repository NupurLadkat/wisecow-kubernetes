# Problem Statement 2 – Python Automation Scripts

## Overview

This project implements two objectives from Problem Statement 2 using Python.

The scripts demonstrate system resource monitoring, application availability checks, threshold-based alerts, HTTP status validation, exception handling, and logging.

## Objectives Implemented

### Objective 1: System Health Monitoring Script

**File:** `system_health_monitor.py`

Developed a Python script to monitor system health by checking:

- CPU utilization
- Memory utilization
- Disk space usage
- Running processes

**Features:**

- Configurable monitoring thresholds.
- Detects resource usage exceeding predefined limits.
- Displays alerts in the terminal.
- Records alerts with timestamps in a log file.
- Uses the `psutil` Python library for system monitoring.

**Configured thresholds:**

| Metric | Threshold |
|---|---:|
| CPU usage | 80% |
| Memory usage | 80% |
| Disk usage | 80% |
| Running processes | 300 |

**Installation:**

```bash
python3 -m pip install psutil
```

**Execution:**

```bash
python3 system_health_monitor.py
```

**Sample output:**

```text
===== SYSTEM HEALTH MONITOR =====

CPU Usage: 43.1%
Memory Usage: 81.4%
Disk Usage: 11.3%
Running Processes: 495

ALERT: High memory usage: 81.4%
ALERT: High process count: 495
```

**Log file:**

The script records alerts in `system_health.log`.

### Objective 4: Application Health Checker

**File:** `application_health_checker.py`

Developed a Python script to monitor application availability by sending HTTP requests and checking HTTP status codes.

**Features:**

- Checks application availability through an HTTP GET request.
- Identifies application status as UP or DOWN.
- Validates successful HTTP responses.
- Handles HTTP errors, connection failures, and timeouts.
- Supports HTTPS certificate verification.
- Records application health results in a log file.
- Accepts an application URL as a command-line argument.

**Execution:**

Check the default Wisecow application:

```bash
python3 application_health_checker.py
```

Check another application:

```bash
python3 application_health_checker.py https://www.google.com
```

**Test 1: Application UP**

Command:

```bash
python3 application_health_checker.py http://127.0.0.1:8080
```

Sample output:

```text
===== APPLICATION HEALTH CHECK =====

Application: http://127.0.0.1:8080
UP - HTTP Status Code: 200
```

**Test 2: Application DOWN**

Command:

```bash
python3 application_health_checker.py http://127.0.0.1:9999
```

Sample output:

```text
===== APPLICATION HEALTH CHECK =====

Application: http://127.0.0.1:9999
DOWN - Application unavailable: Connection refused
```

**Log file:**

The script records successful and unsuccessful checks in `application_health.log`.

### Project Structure

```text
problem-statement-2/
│
├── system_health_monitor.py
├── application_health_checker.py
├── README.md
├── system_health.log
└── application_health.log
```

The log files are generated automatically when the scripts run.

### Technologies Used

- Python 3
- psutil
- urllib
- ssl
- logging
- Linux system monitoring concepts
- HTTP and HTTPS

### Testing and Verification

Both scripts were executed and tested locally on macOS.

**System Health Monitoring:**
- Verified CPU, memory, disk, and process monitoring.
- Confirmed threshold-based alerts.
- Verified timestamped log entries.

**Application Health Checker:**
- Successfully detected an available application returning HTTP 200.
- Successfully detected an unavailable application through connection refusal.
- Verified HTTPS certificate validation using the local mkcert CA certificate.

**Environment note:** The HTTPS test uses a locally generated mkcert certificate. The CA certificate path in the current script is specific to the development Mac and must be configured appropriately on another machine.

### Conclusion

Both selected objectives were implemented successfully using Python.

The scripts demonstrate practical automation skills relevant to system administration, application monitoring, troubleshooting, and DevOps engineering.
