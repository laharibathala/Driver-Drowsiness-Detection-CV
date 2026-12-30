
import cv2
from pathlib import Path
import shutil

# Dataset paths
SOURCE_DIR = Path("dataset/mrlEyes_2018_01/mrlEyes_2018_01")
OUTPUT_DIR = Path("dataset/eye_dataset")

# Image size for CNN
IMG_SIZE = (64, 64)

# Create output folders
open_dir = OUTPUT_DIR / "Open"
closed_dir = OUTPUT_DIR / "Closed"

open_dir.mkdir(parents=True, exist_ok=True)
closed_dir.mkdir(parents=True, exist_ok=True)

open_count = 0
closed_count = 0
skipped_count = 0

print("Starting MRL dataset preprocessing...")

# Read all PNG images from subject folders
image_paths = list(SOURCE_DIR.rglob("*.png"))

print(f"Total images found: {len(image_paths)}")

for index, image_path in enumerate(image_paths, start=1):

    try:
        # Extract filename metadata
        parts = image_path.stem.split("_")

        if len(parts) != 8:
            skipped_count += 1
            continue

        # Eye state is the 5th field
        eye_state = int(parts[4])

        if eye_state not in (0, 1):
            skipped_count += 1
            continue

        # Read image in grayscale
        image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)

        if image is None:
            skipped_count += 1
            continue

        # Resize image
        image = cv2.resize(image, IMG_SIZE)

        # Select destination
        if eye_state == 1:
            destination = open_dir / image_path.name
            open_count += 1
        else:
            destination = closed_dir / image_path.name
            closed_count += 1

        # Save processed image
        success = cv2.imwrite(str(destination), image)

        if not success:
            skipped_count += 1
            if eye_state == 1:
                open_count -= 1
            else:
                closed_count -= 1

    except (ValueError, IndexError):
        skipped_count += 1

    if index % 5000 == 0:
        print(f"Processed {index}/{len(image_paths)} images")

print("\nPreprocessing completed!")
print("--------------------------------")
print(f"Open eye images   : {open_count}")
print(f"Closed eye images : {closed_count}")
print(f"Skipped images    : {skipped_count}")
print(f"Total processed   : {open_count + closed_count}")
print("--------------------------------")
print(f"Dataset saved at: {OUTPUT_DIR}")
