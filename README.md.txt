# FileWatch – File Integrity Monitor

## Week 3 – Continuous Monitoring and Alerts

### Objective
Develop a Python-based tool that continuously monitors files and detects changes automatically.

### Features
- Continuous monitoring every 5 seconds
- SHA-256 file hashing
- Added file detection
- Modified file detection
- Deleted file detection
- Coloured terminal alerts
- Timestamp-based logging
- Configurable ignore rules
- File access error handling
- Clean shutdown using Ctrl+C

### Technologies Used
Python, Hashlib, JSON, Logging, Pathlib and Fnmatch.

### Execution
Run the following command:

`python filewatch.py watch`

Press Ctrl+C to stop monitoring.

### Configuration
The config.json file controls the monitoring interval and ignored file patterns.

### Log File
The filewatch.log file stores detected changes with timestamps.

### Ethical Note
This project is developed for educational purposes only. Monitor only folders you own or have written permission to monitor.

### Internship
SkillMe Cybersecurity Internship – Week 3.