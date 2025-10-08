#!/usr/bin/env python3
"""
reports.py
Generates PDF reports using ReportLab.
Used to create supplier reports with titles, paragraphs, and optional lists.
"""

import logging
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

def generate_report(attachment, title, paragraphs):
    """
    Generate a PDF report.

    Args:
        attachment (str): Path to the output PDF file.
        title (str): Title of the report.
        paragraphs (str or list): Report body text. Can be a single string or a list of strings.
    """
    try:
        styles = getSampleStyleSheet()
        report = SimpleDocTemplate(attachment)

        # Title
        report_title = Paragraph(title, styles["h1"])
        empty_line = Spacer(1, 0.2 * inch)

        # Body (support single string or list of strings)
        if isinstance(paragraphs, str):
            paragraphs = [paragraphs]

        report_body = [Paragraph(p, styles["BodyText"]) for p in paragraphs]

        # Build the PDF
        elements = [report_title, empty_line] + report_body
        report.build(elements)

        logging.info(f"Report generated successfully: {attachment}")
    except Exception as e:
        logging.error(f"Failed to generate report {attachment}: {e}")
