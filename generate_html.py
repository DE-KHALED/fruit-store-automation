#!/usr/bin/env python3
"""
generate_html.py
Reads fruit description files and uploads the data to the Django server.
Each .txt file contains: name, weight, description.
The script converts this into JSON and posts it to the server.
"""

import os
import logging
import requests

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Directories and server URL
DESCRIPTION_DIR = "supplier-data/descriptions/"
UPLOAD_URL = os.getenv("UPLOAD_URL", "http://127.0.0.1/fruits/")  # configurable

def process_description_file(filepath):
    """
    Parse a single .txt file and return a dictionary with fruit data.
    Expected format:
        line 1: name
        line 2: weight (e.g., "500 lbs")
        line 3+: description
    """
    try:
        with open(filepath, "r") as f:
            lines = f.read().splitlines()

        if len(lines) < 3:
            raise ValueError("File does not contain enough lines")

        name = lines[0].strip()
        weight = int(lines[1].split()[0])  # extract numeric part
        description = " ".join(lines[2:]).strip()

        # Match image name with .jpeg extension
        image_name = os.path.splitext(os.path.basename(filepath))[0] + ".jpeg"

        return {
            "name": name,
            "weight": weight,
            "description": description,
            "image_name": image_name,
        }
    except Exception as e:
        logging.error(f"Error processing {filepath}: {e}")
        return None

def upload_fruit_data(data, url=UPLOAD_URL):
    """Send fruit data to the Django server."""
    try:
        response = requests.post(url, json=data)
        if response.status_code == 201:
            logging.info(f"Uploaded {data['name']} successfully.")
        else:
            logging.warning(f"Failed to upload {data['name']}: {response.status_code}")
    except requests.exceptions.RequestException as e:
        logging.error(f"Request failed for {data['name']}: {e}")

def main():
    """Process all description files and upload them."""
    if not os.path.exists(DESCRIPTION_DIR):
        logging.error(f"Description directory not found: {DESCRIPTION_DIR}")
        return

    for filename in os.listdir(DESCRIPTION_DIR):
        if filename.endswith(".txt"):
            filepath = os.path.join(DESCRIPTION_DIR, filename)
            fruit_data = process_description_file(filepath)
            if fruit_data:
                upload_fruit_data(fruit_data)

if __name__ == "__main__":
    main()
