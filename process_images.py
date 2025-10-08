#!/usr/bin/env python3
"""
process_images.py
Converts all .tiff images in the supplier-data/images folder
to 600x400 .jpeg images for use in the online catalog.
"""

import os
import logging
from PIL import Image

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Directories
INPUT_DIR = "supplier-data/images/"
OUTPUT_DIR = "supplier-data/images/"   # same folder, but could be changed

def convert_images(input_dir=INPUT_DIR, output_dir=OUTPUT_DIR, size=(600, 400)):
    """Convert all .tiff images in input_dir to .jpeg format with given size."""
    os.makedirs(output_dir, exist_ok=True)

    for filename in os.listdir(input_dir):
        if filename.lower().endswith(".tiff"):
            input_path = os.path.join(input_dir, filename)
            output_filename = os.path.splitext(filename)[0] + ".jpeg"
            output_path = os.path.join(output_dir, output_filename)

            try:
                with Image.open(input_path) as img:
                    img = img.resize(size).convert("RGB")
                    img.save(output_path, "JPEG")
                    logging.info(f"Converted {filename} → {output_filename}")
            except Exception as e:
                logging.error(f"Failed to process {filename}: {e}")

if __name__ == "__main__":
    convert_images()
