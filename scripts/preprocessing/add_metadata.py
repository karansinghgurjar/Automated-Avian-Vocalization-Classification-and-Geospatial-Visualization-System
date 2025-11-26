import os
from datetime import datetime
import shutil

INPUT_DIR = "spec_data"
OUTPUT_DIR = "spec_data_with_meta"

# Dummy location (replace with actual GPS if available)
DUMMY_LOCATION = "lat_28.61_lon_77.23"

os.makedirs(OUTPUT_DIR, exist_ok=True)

for species in os.listdir(INPUT_DIR):
    species_dir = os.path.join(INPUT_DIR, species)
    out_species_dir = os.path.join(OUTPUT_DIR, species)
    os.makedirs(out_species_dir, exist_ok=True)

    for file in os.listdir(species_dir):
        if file.endswith(".png"):
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            new_name = f"{timestamp}_{DUMMY_LOCATION}_{file}"
            src = os.path.join(species_dir, file)
            dst = os.path.join(out_species_dir, new_name)
            shutil.copy(src, dst)

print("✅ Metadata-added filenames saved to:", OUTPUT_DIR)
