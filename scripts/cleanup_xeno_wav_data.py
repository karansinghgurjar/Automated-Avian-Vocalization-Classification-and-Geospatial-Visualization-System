import os
import json
import shutil

# Paths
json_path = "models/saved/species_locations.json"
xeno_dir = "xeno_wav_data"

# Load valid species from JSON
with open(json_path, "r") as f:
    valid_species = set(json.load(f).keys())

# Scan folders in xeno_wav_data
all_folders = [folder for folder in os.listdir(xeno_dir) if os.path.isdir(os.path.join(xeno_dir, folder))]

# Track deleted
deleted = []

# Compare and delete mismatched folders
for folder in all_folders:
    if folder not in valid_species:
        folder_path = os.path.join(xeno_dir, folder)
        shutil.rmtree(folder_path)
        deleted.append(folder)

# Summary
print(f"✅ Cleanup complete. Deleted {len(deleted)} folders:")
for d in deleted:
    print(f" - {d}")
