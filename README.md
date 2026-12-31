# File Reconnaissance & SOC Monitoring Lab

A hands-on cybersecurity lab demonstrating endpoint system information discovery, Python-based log collection, JSON logging, and SIEM monitoring using Splunk.

## Project Overview

This project simulates an authorized endpoint reconnaissance activity in a controlled local environment.

A Python collector gathers basic system information after explicit user consent, stores the results in JSON format, and allows the generated logs to be analyzed in Splunk.

A separate Python dashboard displays the collected system information in a simple graphical interface.

## Key Features

- User-consent-based system information collection.
- Python-based endpoint reconnaissance.
- JSON log generation.
- Local SOC monitoring dashboard.
- Splunk SIEM log ingestion and analysis.
- Basic SPL queries for event investigation.

## Technologies Used

- Python 3
- Splunk Enterprise
- Windows 11
- PowerShell
- JSON
- Tkinter

## Project Structure

```text
File-Recon-Lab/
│
├── collector.py
├── dashboard.py
├── Happy_New_Year.txt
├── launcher.bat
├── README.md
├── .gitignore
│
├── logs/
│   └── .gitkeep
│
└── screenshots/
    ├── 01-collector-output.png
    ├── 02-json-log.png
    ├── 03-splunk-results.png
    └── 04-soc-dashboard.png
```

## How It Works

1. The user launches the lab using `launcher.bat`.
2. The collector requests explicit permission before collecting information.
3. After consent, Python collects:
   - Username
   - Hostname
   - Operating system
   - OS version
   - System architecture
   - Timestamp
4. Information is saved in `logs/system_info.json`.
5. The dashboard displays the collected information.
6. JSON logs are ingested into Splunk for analysis.

## Splunk Analysis

Example SPL query used to investigate collected system information:

```spl
index=* source="*system_info.json"
| table _time username hostname operating_system os_version architecture
```

This query displays relevant endpoint information in a structured table.

## MITRE ATT&CK Mapping

| Technique | ID | Description |
|---|---|---|
| System Information Discovery | T1082 | Gathering operating system and system details |

## Screenshots

### 1. Collector Execution
![Collector Output](screenshots/01-collector-output.png)

### 2. JSON Log Generation
![JSON Log](screenshots/02-json-log.png)

### 3. Splunk SIEM Results
![Splunk Results](screenshots/03-splunk-results.png)

### 4. SOC Monitoring Dashboard
![SOC Dashboard](screenshots/04-soc-dashboard.png)

## Learning Outcomes

- Understanding endpoint reconnaissance.
- Working with Python for basic security automation.
- Generating and analyzing structured JSON logs.
- Ingesting endpoint logs into Splunk.
- Writing basic SPL queries.
- Understanding MITRE ATT&CK technique mapping.

## Security & Disclaimer

This project is developed strictly for educational purposes and authorized local testing.

System information is collected only after explicit user consent. No credentials are collected, and no information is secretly transmitted to external servers.

## Author

**Aryan Pandita**

GitHub: [aryan20151](https://github.com/aryan20151)
