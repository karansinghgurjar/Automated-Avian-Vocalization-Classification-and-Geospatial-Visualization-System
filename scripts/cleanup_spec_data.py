import os
import json
import shutil

# Paths
json_path = "models/saved/species_locations.json"
spec_data_dir = "spec_data"

# Load allowed species from JSON
with open(json_path, "r") as f:
    allowed_species = set(json.load(f).keys())

# List folders in spec_data
all_species_folders = [
    folder for folder in os.listdir(spec_data_dir)
    if os.path.isdir(os.path.join(spec_data_dir, folder))
]

# Delete folders not in allowed species list
deleted = []
for folder in all_species_folders:
    if folder not in allowed_species:
        folder_path = os.path.join(spec_data_dir, folder)
        shutil.rmtree(folder_path)
        deleted.append(folder)

# Summary
print(f"✅ Cleanup complete. Deleted {len(deleted)} folders from spec_data:")
for name in deleted:
    print(f" - {name}")
