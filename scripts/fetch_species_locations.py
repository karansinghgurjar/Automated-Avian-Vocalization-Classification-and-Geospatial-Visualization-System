# scripts/fetch_species_locations.py
import requests
import time
import json

species_file = "models/saved/trained_species.txt"
output_file = "models/saved/species_locations.json"
gbif_api = "https://api.gbif.org/v1/occurrence/search"

species_locations = {}

with open(species_file, "r") as f:
    species_list = [line.strip().replace("_", " ") for line in f.readlines()]

for species in species_list:
    print(f"🔍 Fetching locations for: {species}")
    params = {
        "scientificName": species,
        "hasCoordinate": "true",
        "limit": 100
    }
    try:
        res = requests.get(gbif_api, params=params, timeout=15)
        res.raise_for_status()
        data = res.json()

        points = []
        for record in data.get("results", []):
            if "decimalLatitude" in record and "decimalLongitude" in record:
                points.append({
                    "lat": record["decimalLatitude"],
                    "lng": record["decimalLongitude"]
                })

        species_key = species.replace(" ", "_")
        species_locations[species_key] = points
        print(f"✅ {species_key}: {len(points)} locations")

    except Exception as e:
        print(f"❌ Failed for {species}: {e}")

    time.sleep(1.5)  # Be nice to GBIF API

# Save result
with open(output_file, "w") as f:
    json.dump(species_locations, f, indent=2)

print(f"\n📍 Location data saved to {output_file}")
