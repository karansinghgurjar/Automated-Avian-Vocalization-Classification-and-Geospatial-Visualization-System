# scripts/map_view.py
import json
import folium
import sys
import os

# 🐦 Predicted species from CLI argument
predicted_species = sys.argv[1] if len(sys.argv) > 1 else "Gracula_religiosa"
species_file = "models/saved/species_locations.json"

# 📄 Load JSON with species location data
with open(species_file, "r") as f:
    species_data = json.load(f)

# 🔁 Normalize casing: find matching key regardless of case
all_keys = list(species_data.keys())
matched_key = next((k for k in all_keys if k.lower() == predicted_species.lower()), None)

# ❌ Handle species not found
if not matched_key or not species_data[matched_key]:
    print(f"❌ No location data found for {predicted_species}")
    sys.exit(1)

points = species_data[matched_key]
print(f"🗺️ Mapping {len(points)} sightings of {matched_key.replace('_', ' ')}")

# 🗺️ Create Folium map centered on the first point
m = folium.Map(location=[points[0]["lat"], points[0]["lng"]], zoom_start=4)

# 🔵 Add circle markers for all points
for pt in points:
    folium.CircleMarker(
        location=[pt["lat"], pt["lng"]],
        radius=4,
        color="blue",
        fill=True,
        fill_opacity=0.7
    ).add_to(m)

# 💾 Save to HTML file
os.makedirs("outputs", exist_ok=True)
map_file = f"outputs/{matched_key}_map.html"
m.save(map_file)
print(f"✅ Map saved to: {map_file}")

import webbrowser
webbrowser.open("file://" + os.path.abspath(map_file))
