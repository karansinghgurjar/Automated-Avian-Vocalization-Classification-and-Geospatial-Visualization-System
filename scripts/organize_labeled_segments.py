# scripts/organize_labeled_segments.py

import os
import pandas as pd
import shutil

# Parameters
PREDICTIONS_CSV = "results/birdnet_predictions.csv"
SEGMENTS_DIR = "data/segmented_audio/unfiltered/"
OUTPUT_DIR = "data/train/"
CONFIDENCE_THRESHOLD = 0.9

# Load predictions
df = pd.read_csv(PREDICTIONS_CSV)

# Filter predictions
filtered = df[df["confidence"] >= CONFIDENCE_THRESHOLD]

# Create species-wise folders and copy files
for _, row in filtered.iterrows():
    filename = row["file"]
    species = row["scientific"].replace(" ", "_")  # safer for folder names

    source_path = os.path.join(SEGMENTS_DIR, filename)
    target_dir = os.path.join(OUTPUT_DIR, species)
    os.makedirs(target_dir, exist_ok=True)
    shutil.copy(source_path, os.path.join(target_dir, filename))

print(f"✅ Labeled segments copied to: {OUTPUT_DIR}")
