# scripts/update_migratory_species.py
import pandas as pd
import requests
from bs4 import BeautifulSoup
import time
import os

CSV_FILE = "india_bird_species_curated.csv"
LOCAL_LIST_FILE = "migratory_species_list.txt"

SOURCE_URLS = [
    "https://www.wwfindia.org/about_wwf/priority_species/birds/migratory_birds_in_india/",
    "https://en.wikipedia.org/wiki/List_of_migratory_birds",
    "https://indianbirds.thedynamicnature.com/migratory-birds-in-india.html"
]

def fetch_species_from_url(url):
    """Scrape species names from a given URL."""
    try:
        print(f"🌐 Fetching: {url}")
        resp = requests.get(url, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        text = soup.get_text(separator="\n")
        candidates = set()
        for line in text.split("\n"):
            line = line.strip()
            if len(line.split()) == 2:  # Likely "Genus species"
                if line[0].isupper():
                    candidates.add(line.replace(" ", "_"))
        return candidates
    except Exception as e:
        print(f"⚠️ Failed to fetch {url}: {e}")
        return set()

def load_local_list():
    """Load species names from local file."""
    if os.path.exists(LOCAL_LIST_FILE):
        print(f"📂 Loading local list from {LOCAL_LIST_FILE}")
        with open(LOCAL_LIST_FILE, "r", encoding="utf-8") as f:
            return {line.strip().replace(" ", "_") for line in f if line.strip()}
    return set()

def verify_with_gbif(species_name):
    """Check if species is present in India using GBIF API."""
    try:
        url = f"https://api.gbif.org/v1/species/match?name={species_name.replace('_', ' ')}"
        resp = requests.get(url, timeout=10)
        data = resp.json()
        if "usageKey" in data:
            key = data["usageKey"]
            occ_url = f"https://api.gbif.org/v1/occurrence/search?taxon_key={key}&country=IN&limit=1"
            occ_resp = requests.get(occ_url, timeout=10)
            occ_data = occ_resp.json()
            return occ_data.get("count", 0) > 0
    except:
        pass
    return False

def main():
    # Load existing CSV
    df = pd.read_csv(CSV_FILE)
    existing_species = set(df["scientific_name"].tolist())

    # Step 1: Scrape species
    all_candidates = set()
    for url in SOURCE_URLS:
        all_candidates.update(fetch_species_from_url(url))
        time.sleep(1)

    # Step 2: Load local file as backup
    if not all_candidates:
        all_candidates.update(load_local_list())

    print(f"🔍 Found {len(all_candidates)} raw candidate species.")

    # Step 3: Verify with GBIF for India
    verified_species = set()
    for sp in sorted(all_candidates):
        if verify_with_gbif(sp):
            verified_species.add(sp)
            print(f"✅ Verified: {sp}")
        else:
            print(f"❌ Not in India: {sp}")
        time.sleep(0.2)

    print(f"📊 Verified {len(verified_species)} migratory species in India.")

    # Step 4: Add missing to CSV
    new_entries = []
    for sp in verified_species:
        if sp not in existing_species:
            new_entries.append({
                "scientific_name": sp,
                "common_name": "",
                "status": "Migratory",
                "migration_season": "Unknown"
            })

    if new_entries:
        df = pd.concat([df, pd.DataFrame(new_entries)], ignore_index=True)
        df.to_csv(CSV_FILE, index=False)
        print(f"✅ Added {len(new_entries)} new migratory species to {CSV_FILE}")
    else:
        print("ℹ️ No new species to add.")

if __name__ == "__main__":
    main()
