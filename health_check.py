#!/usr/bin/env python3
"""
health_check.py
Monitors system health (CPU, disk, memory, hostname) and sends alerts via email if thresholds are exceeded.
"""

import os
import shutil
import psutil
import socket
import logging
import send_email as emails

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Email configuration (can be overridden with environment variables)
SENDER = os.getenv("EMAIL_SENDER", "automation@example.com")
RECIPIENT = os.getenv("EMAIL_RECIPIENT", "student@example.com")
BODY = "Please check your system and resolve the issue as soon as possible."

def check_cpu(threshold=80):
    """Return True if CPU usage is over threshold%."""
    usage = psutil.cpu_percent(1)
    logging.info(f"CPU usage: {usage}%")
    return usage > threshold

def check_disk(threshold=20):
    """Return True if available disk space is less than threshold%."""
    du = shutil.disk_usage("/")
    percent_free = du.free / du.total * 100
    logging.info(f"Disk free: {percent_free:.2f}%")
    return percent_free < threshold

def check_memory(threshold=100):
    """Return True if available memory is less than threshold MB."""
    available = psutil.virtual_memory().available / (1024 * 1024)
    logging.info(f"Available memory: {available:.2f} MB")
    return available < threshold

def check_hostname():
    """Return True if localhost cannot be resolved to 127.0.0.1."""
    try:
        ip = socket.gethostbyname("localhost")
        logging.info(f"localhost resolves to {ip}")
        return ip != "127.0.0.1"
    except socket.error as e:
        logging.error(f"Hostname resolution failed: {e}")
        return True

def send_alert(subject):
    """Send an alert email with the given subject."""
    message = emails.generate_email(SENDER, RECIPIENT, subject, BODY, None)
    emails.send_email(message)
    logging.warning(f"Alert sent: {subject}")

def main():
    """Run all health checks and send alerts if needed."""
    error_messages = []

    if check_cpu():
        error_messages.append("Error - CPU usage is over 80%")
    if check_disk():
        error_messages.append("Error - Available disk space is less than 20%")
    if check_memory():
        error_messages.append("Error - Available memory is less than 100MB")
    if check_hostname():
        error_messages.append("Error - localhost cannot be resolved to 127.0.0.1")

    for error in error_messages:
        send_alert(error)

if __name__ == "__main__":
    main()
