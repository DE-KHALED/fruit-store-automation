## Overview
This project automates the workflow of an online fruit store. It processes supplier data (images and text descriptions), generates product catalogs, uploads data to a Django server, creates PDF reports, and sends email notifications. Additionally, it includes a system health check script that monitors CPU, memory, disk, and hostname resolution, sending alerts if issues are detected.

This project was developed as the capstone for the Google IT Automation with Python Professional Certificate and has been refactored for production‑readiness.

## Features
Image Processing: Converts .tiff images to .jpeg (600x400).

Data Parsing & Upload: Reads product descriptions from .txt files and uploads them to a Django server.

Image Upload: Sends processed images to the server.

Report Generation: Creates PDF reports with product details using ReportLab.

Email Automation: Sends reports via email with optional attachments.

System Monitoring: Runs health checks (CPU, disk, memory, hostname) and sends alerts if thresholds are exceeded.

## Technologies Used
- Python 3
- Pillow (image processing)
- Requests (HTTP requests)
- ReportLab (PDF generation)
- smtplib / email (email automation)
- psutil (system monitoring)

## Skills Demonstrated
- Writing modular, production‑ready Python scripts
- Error handling, logging, and configuration management
- Automating workflows across multiple domains (files, APIs, email, monitoring)
- Building end‑to‑end solutions simulating real DevOps/Data/Cloud tasks


## Project Structure
fruit-store-automation/
├── process_images.py      # Convert .tiff to .jpeg
├── generate_html.py       # Parse descriptions & upload JSON data
├── upload_data.py         # Upload images to server
├── reports.py             # Generate PDF reports
├── report_email.py        # Build report & send via email
├── send_email.py          # Utility for sending emails
├── health_check.py        # System monitoring & alerts
├── sample_data/           # Example input files (.tif, .txt)
├── output/                # Generated outputs (HTML, PDF, images)
└── README.md              # Project documentation

## Running the Scripts
```bash

python3 process_images.py

python3 generate_html.py

python3 upload_data.py

python3 report_email.py

python3 health_check.py
```

## Configuration
Server URLs and email addresses can be set via environment variables:

```bash
export UPLOAD_URL="http://<server-ip>/fruits/"
export SMTP_SERVER="localhost"
export EMAIL_SENDER="automation@example.com"
export EMAIL_RECIPIENT="admin@example.com"
```

## Example Report
The generated PDF includes:

```text
Processed Update on October 07, 2025
------------------------------------
name: Apple
weight: 500 lbs

name: Banana
weight: 300 lbs
```
## Future Improvements
Add Docker support for easier deployment.

Integrate with cloud storage (AWS S3, GCP Storage).

Add scheduling (cron jobs) for full automation.

Extend health checks with service monitoring.

