#!/usr/bin/env python3
"""
send_email.py
Generates and sends emails with optional attachments.
Used to notify suppliers with reports (e.g., PDF attachments).
"""

import os
import logging
import mimetypes
import smtplib
import email.message

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Default SMTP server (can be overridden with environment variable)
SMTP_SERVER = os.getenv("SMTP_SERVER", "localhost")

def generate_email(sender, recipient, subject, body, attachment_path=None):
    """
    Create an email message with optional attachment.
    """
    message = email.message.EmailMessage()
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content(body)

    if attachment_path:
        try:
            mime_type, _ = mimetypes.guess_type(attachment_path)
            if mime_type is None:
                mime_type = "application/octet-stream"
            maintype, subtype = mime_type.split("/", 1)

            with open(attachment_path, "rb") as ap:
                message.add_attachment(
                    ap.read(),
                    maintype=maintype,
                    subtype=subtype,
                    filename=os.path.basename(attachment_path),
                )
            logging.info(f"Attached file: {attachment_path}")
        except Exception as e:
            logging.error(f"Failed to attach file {attachment_path}: {e}")

    return message

def send_email(message, smtp_server=SMTP_SERVER):
    """
    Send the email message using the given SMTP server.
    """
    try:
        with smtplib.SMTP(smtp_server) as server:
            server.send_message(message)
            logging.info("Email sent successfully.")
    except Exception as e:
        logging.error(f"Failed to send email: {e}")
