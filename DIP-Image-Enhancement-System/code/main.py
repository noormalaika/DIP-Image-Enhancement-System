#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import sys
import os
import cv2

# 1. Setup paths relative to this script's location
# This ensures it works regardless of where your terminal is opened
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, "images", "input")
OUTPUT_DIR = os.path.join(BASE_DIR, "images", "output")
RESULTS_DIR = os.path.join(BASE_DIR, "results")

# Add functions folder to path
sys.path.append(os.path.join(BASE_DIR, 'code', 'functions'))

# Import your task functions
from task1_basics        import task1_image_basics
from task2_sampling      import task2_sampling_quantization
from task3_geometric     import task3_geometric_transforms
from task4_intensity     import task4_intensity_transforms
from task5_histogram     import task5_histogram_processing
from task6_pipeline      import process_image

def get_input_images():
    """Returns a list of valid image paths from the input folder."""
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')
    files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(valid_extensions)]
    return files

print("\n" + "="*50)
print("  SMART IMAGE ENHANCEMENT & ANALYSIS SYSTEM")
print("="*50)

# Get all images from images/input/
image_files = get_input_images()

if not image_files:
    print(f"\n[!] No images found in: {INPUT_DIR}")
    print("Please drop an image file there and run again.")
    sys.exit()

print(f"Found {len(image_files)} image(s) to process.")

# Loop through every image found
for filename in image_files:
    IMAGE_PATH = os.path.join(INPUT_DIR, filename)
    
    print(f"\n" + "-"*30)
    print(f"PROCESSING: {filename}")
    print("-"*30)

    try:
        # Phase 1: Basics
        img_gray = task1_image_basics(IMAGE_PATH)

        # Phase 2: Sampling
        task2_sampling_quantization(img_gray)

        # Phase 3: Geometric
        task3_geometric_transforms(img_gray)

        # Phase 4: Intensity (returns log-transformed for better histogram results)
        img_log = task4_intensity_transforms(img_gray)

        # Phase 5: Histogram
        task5_histogram_processing(img_log)

        # Phase 6: Final Pipeline
        # We define a custom output name based on the input name
        output_name = f"enhanced_{filename}"
        final_output_path = os.path.join(OUTPUT_DIR, output_name)
        process_image(IMAGE_PATH, output_path=final_output_path)

        print(f"\n✓ Finished processing: {filename}")

    except Exception as e:
        print(f"\n[ERROR] Failed to process {filename}: {e}")

print("\n" + "="*50)
print("ALL IMAGES PROCESSED. Check 'results/' and 'images/output/'")
print("="*50)

