#!/usr/bin/env python3
"""
upload_data.py
Uploads all .jpeg images from the supplier-data/images folder
to the Django server.
"""

import os
import logging
import requests

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Directories and server URL
IMAGE_DIR = "supplier-data/images/"
UPLOAD_URL = os.getenv("UPLOAD_URL", "http://127.0.0.1/upload/")  # configurable

def upload_image(filepath, url=UPLOAD_URL):
    """Upload a single image file to the server."""
    try:
        with open(filepath, "rb") as opened:
            response = requests.post(url, files={"file": opened})
        if response.status_code == 201:
            logging.info(f"Uploaded {os.path.basename(filepath)} successfully.")
        else:
            logging.warning(f"Failed to upload {os.path.basename(filepath)}: {response.status_code}")
    except requests.exceptions.RequestException as e:
        logging.error(f"Request failed for {filepath}: {e}")

def main():
    """Upload all .jpeg images from IMAGE_DIR."""
    if not os.path.exists(IMAGE_DIR):
        logging.error(f"Image directory not found: {IMAGE_DIR}")
        return

    for filename in os.listdir(IMAGE_DIR):
        if filename.lower().endswith(".jpeg"):
            filepath = os.path.join(IMAGE_DIR, filename)
            upload_image(filepath)

if __name__ == "__main__":
    main()
