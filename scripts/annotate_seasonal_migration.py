import json

# Load your species-location data
loc_path = "models/saved/species_locations.json"
with open(loc_path, "r") as f:
    species_locations = json.load(f)

# Load migratory status (created previously, boolean flags)
status_path = "migratory_status.json"
with open(status_path, "r") as f:
    migr_status = json.load(f)  # sp -> "migratory" / "resident"

# Define known seasonal migrants with season information
# (Example list—expand as needed)
seasonal_migrants = {
    "Tringa_glareola": "winter",
    "Hirundo_rustica": "summer",
    "Motacilla_cinerea": "winter",
    "Lanius_cristatus": "winter",
    "Phylloscopus_trochiloides": "winter",
    "Sturnus_roseus": "winter",
    "Luscinia_svecica": "winter",
    "Anas_clypeata": "winter"
    # ... extend with your full seasonal list
}

# Annotate each species
updated = {}
for sp, coords in species_locations.items():
    is_migr = migr_status.get(sp, "resident") == "migratory"
    season = seasonal_migrants.get(sp, None)

    updated[sp] = {
        "locations": coords,
        "migratory": is_migr,
        "seasonal": season or ("non-migratory" if not is_migr else "unknown")
    }

# Save annotated JSON
annotated_path = "models/saved/species_locations_annotated.json"
with open(annotated_path, "w") as f:
    json.dump(updated, f, indent=2)

print(f"✅ Annotated {len(updated)} species. Output saved to {annotated_path}")
