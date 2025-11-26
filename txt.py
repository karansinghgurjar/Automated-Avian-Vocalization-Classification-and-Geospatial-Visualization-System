import pandas as pd
import requests
from bs4 import BeautifulSoup
import re

CSV_FILE = "india_bird_species_curated.csv"

# 1. Scraping sources for migratory bird list
def scrape_migratory_species():
    species_list = set()

    sources = [
        "https://www.wwfindia.org/about_wwf/priority_species/birds/migratory_birds_in_india/",
        "https://en.wikipedia.org/wiki/List_of_migratory_birds_of_India",
        "https://indianbirds.thedynamicnature.com/migratory-birds-in-india.html"
    ]

    for url in sources:
        print(f"🌐 Fetching: {url}")
        try:
            resp = requests.get(url, timeout=10)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "html.parser")
            text = soup.get_text(" ", strip=True)

            # Match scientific names format: Genus species
            found = re.findall(r"\b([A-Z][a-z]+ [a-z]+)\b", text)
            for name in found:
                species_list.add(name.strip())

        except Exception as e:
            print(f"⚠️ Failed to fetch {url}: {e}")

    return sorted(species_list)


# 2. Detect migration season from Wikipedia
def detect_migration_season(scientific_name):
    wiki_url = f"https://en.wikipedia.org/wiki/{scientific_name.replace(' ', '_')}"
    try:
        resp = requests.get(wiki_url, timeout=8)
        resp.raise_for_status()
        text = resp.text.lower()

        if any(k in text for k in ["winter visitor", "winter migrant", "winters in", "arrives in winter"]):
            return "Winter"
        elif any(k in text for k in ["summer visitor", "summer migrant", "breeds in summer", "arrives in summer"]):
            return "Summer"
        elif any(k in text for k in ["breeds in", "winters in"]) and "summer" in text and "winter" in text:
            return "Both"
        else:
            return "Winter"  # default
    except:
        return "Winter"  # fallback if not found


# 3. Update CSV
def update_csv(migratory_species):
    df = pd.read_csv(CSV_FILE)

    # Ensure columns exist
    for col in ["common_name", "scientific_name", "status", "migration_season"]:
        if col not in df.columns:
            df[col] = ""

    added_count = 0
    updated_count = 0
    season_counter = {"Winter": 0, "Summer": 0, "Both": 0}

    for sci_name in migratory_species:
        # Find row with matching scientific name
        match = df[df["scientific_name"].str.lower() == sci_name.lower()]

        season = detect_migration_season(sci_name)
        season_counter[season] = season_counter.get(season, 0) + 1

        if not match.empty:
            idx = match.index[0]
            if df.at[idx, "status"] != "Migratory" or df.at[idx, "migration_season"] != season:
                df.at[idx, "status"] = "Migratory"
                df.at[idx, "migration_season"] = season
                updated_count += 1
        else:
            df = pd.concat([df, pd.DataFrame({
                "common_name": [""],  # leave blank for now
                "scientific_name": [sci_name],
                "status": ["Migratory"],
                "migration_season": [season]
            })], ignore_index=True)
            added_count += 1

    df.to_csv(CSV_FILE, index=False)

    print("\n📊 Update Summary:")
    print(f"✅ Added species: {added_count}")
    print(f"🔄 Updated species: {updated_count}")
    print(f"❄ Winter: {season_counter['Winter']}")
    print(f"☀ Summer: {season_counter['Summer']}")
    print(f"🌏 Both: {season_counter['Both']}")


if __name__ == "__main__":
    migratory_species = scrape_migratory_species()
    update_csv(migratory_species)
