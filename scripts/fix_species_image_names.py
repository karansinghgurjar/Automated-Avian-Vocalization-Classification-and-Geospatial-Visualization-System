import os
import json
import difflib

species_json_path = "models/saved/species_locations.json"
image_dir = "species_images"

with open(species_json_path, "r") as f:
    expected_species = set(json.load(f).keys())

# Track actual image base names (without extension)
actual_files = [f for f in os.listdir(image_dir) if f.lower().endswith(".jpg")]
actual_names = set(f.rsplit(".", 1)[0] for f in actual_files)

# Keep track of used original files
used_files = set()

for species in expected_species:
    if species in actual_names:
        continue  # already named correctly

    # Try to find a close unused match
    candidates = list(actual_names - used_files)
    matches = difflib.get_close_matches(species, candidates, n=1, cutoff=0.6)

    if matches:
        match = matches[0]
        old_path = os.path.join(image_dir, match + ".jpg")
        new_path = os.path.join(image_dir, species + ".jpg")

        print(f"🔁 Renaming '{match}.jpg' → '{species}.jpg'")
        try:
            os.rename(old_path, new_path)
            used_files.add(match)
        except FileNotFoundError:
            print(f"⚠️ File already moved or missing: {match}.jpg")

print("\n✅ Renaming completed cleanly.")
