import requests
import time

# Load species list (Genus species format)
with open("species_query_list.txt", "r") as f:
    species_list = [line.strip() for line in f.readlines()]

migratory_species = []
not_migratory = []
unknown = []

headers = {
    "User-Agent": "BirdProject/1.0 (your_email@example.com)"
}

for name in species_list:
    try:
        # Step 1: Search GBIF species key
        search_url = f"https://api.gbif.org/v1/species/match?name={name}"
        response = requests.get(search_url, headers=headers).json()

        if "usageKey" not in response:
            unknown.append(name)
            continue

        key = response["usageKey"]

        # Step 2: Fetch species details
        traits_url = f"https://api.gbif.org/v1/species/{key}"
        traits_response = requests.get(traits_url, headers=headers).json()

        desc = (traits_response.get("habitats") or []) + \
               (traits_response.get("vernacularNames") or []) + \
               [traits_response.get("remarks", ""), traits_response.get("habitat", "")]

        # Simple rule-based check for the word "migratory"
        joined_info = " ".join([str(x).lower() for x in desc])
        if "migratory" in joined_info or "migration" in joined_info:
            migratory_species.append(name)
        else:
            not_migratory.append(name)

        print(f"✅ Checked: {name}")

    except Exception as e:
        print(f"⚠️ Failed: {name} ({e})")
        unknown.append(name)

    time.sleep(1)  # polite delay for API

# Save results
with open("migratory_species.txt", "w") as f:
    f.write("\n".join(migratory_species))

with open("non_migratory_species.txt", "w") as f:
    f.write("\n".join(not_migratory))

with open("unknown_species.txt", "w") as f:
    f.write("\n".join(unknown))

print(f"\n✅ Done: {len(migratory_species)} migratory, {len(not_migratory)} non-migratory, {len(unknown)} unknown.")
