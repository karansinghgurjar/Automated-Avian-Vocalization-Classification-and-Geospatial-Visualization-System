import os
import json

# Paths
json_path = "models/saved/species_locations.json"
images_dir = "species_images"

# Load species from JSON
with open(json_path, "r") as f:
    species_data = json.load(f)

species_in_json = set(species_data.keys())
species_with_images = set()

# Collect species with existing image files
for fname in os.listdir(images_dir):
    if fname.endswith(".jpg"):
        species_name = os.path.splitext(fname)[0]
        species_with_images.add(species_name)

# Find missing species
missing_species = species_in_json - species_with_images

# Report
if missing_species:
    print(f"❌ Missing images for {len(missing_species)} species:\n")
    for species in sorted(missing_species):
        print(f"- {species}")
else:
    print("✅ All species in JSON have corresponding images.")
