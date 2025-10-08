#!/usr/bin/env python3
"""
report_email.py
Generates a PDF report of fruit data and emails it to the supplier.
"""

import os
import datetime
import logging
import reports
import send_email as emails

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

DESCRIPTION_DIR = "supplier-data/descriptions/"
ATTACHMENT_PATH = "output/processed.pdf"

# Email configuration (can be overridden with environment variables)
SENDER = os.getenv("EMAIL_SENDER", "automation@example.com")
RECIPIENT = os.getenv("EMAIL_RECIPIENT", "student@example.com")
SUBJECT = "Upload Completed - Online Fruit Store"
BODY = (
    "All fruits are uploaded to our website successfully. "
    "A detailed list is attached to this email."
)

def build_paragraph(description_dir=DESCRIPTION_DIR):
    """
    Read all .txt files in description_dir and build a report paragraph.
    """
    parts = []
    for filename in os.listdir(description_dir):
        if filename.endswith(".txt"):
            filepath = os.path.join(description_dir, filename)
            try:
                with open(filepath, "r") as f:
                    lines = f.read().splitlines()
                    if len(lines) >= 2:
                        name = lines[0].strip()
                        weight = lines[1].strip()
                        parts.append(f"name: {name}<br/>weight: {weight}<br/><br/>")
                    else:
                        logging.warning(f"File {filename} does not have enough lines.")
            except Exception as e:
                logging.error(f"Failed to read {filename}: {e}")
    return "".join(parts)

def main():
    today = datetime.date.today().strftime("%B %d, %Y")
    title = f"Processed Update on {today}"

    # Build report content
    paragraph = build_paragraph()

    # Generate PDF report
    reports.generate_report(ATTACHMENT_PATH, title, paragraph)

    # Generate and send email
    message = emails.generate_email(SENDER, RECIPIENT, SUBJECT, BODY, ATTACHMENT_PATH)
    emails.send_email(message)

    logging.info("Report generated and email sent successfully.")

if __name__ == "__main__":
    main()
