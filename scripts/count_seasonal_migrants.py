import json

# Path to the annotated species JSON
json_path = "models/saved/species_locations_annotated.json"

# Load annotated data
with open(json_path, "r") as f:
    data = json.load(f)

# Counters
seasonal_counts = {
    "winter": 0,
    "summer": 0,
    "unknown": 0,
    "non-migratory": 0
}

# Lists of species per category
seasonal_species = {
    "winter": [],
    "summer": [],
    "unknown": [],
    "non-migratory": []
}

# Count seasonal migratory birds
for species, details in data.items():
    season = details.get("seasonal", "unknown")
    if season not in seasonal_counts:
        season = "unknown"  # Handle unexpected values

    seasonal_counts[season] += 1
    seasonal_species[season].append(species)

# Output results
print("📊 Seasonal Migration Summary:\n")
for season, count in seasonal_counts.items():
    print(f"{season.title():<15}: {count} species")

# Optionally save the list of seasonal migrants
output_path = "scripts/seasonal_migration_summary.json"
with open(output_path, "w") as f:
    json.dump(seasonal_species, f, indent=2)

print(f"\n✅ Species lists saved to: {output_path}")
