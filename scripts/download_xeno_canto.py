import os
import requests
import pandas as pd
from tqdm import tqdm
import time

# Load curated species CSV
csv_path = "india_bird_species_curated.csv"
df = pd.read_csv(csv_path)

# Ensure output directory exists
output_dir = "xeno_wav_data"
os.makedirs(output_dir, exist_ok=True)

def download_wav_files(species_name):
    print(f"\n🔍 Searching for: {species_name}")
    base_url = f"https://xeno-canto.org/api/2/recordings?query={species_name.replace(' ', '%20')}"

    try:
        response = requests.get(base_url)
        data = response.json()

        if "recordings" not in data or len(data["recordings"]) == 0:
            print("❌ No recordings found.")
            return

        recordings = data["recordings"]
        species_dir = os.path.join(output_dir, species_name.replace(" ", "_"))
        
        # ✅ Skip if already downloaded
        if os.path.exists(species_dir) and len(os.listdir(species_dir)) >= 5:
            print(f"✅ Already downloaded: {species_name} — skipping.")
            return

        os.makedirs(species_dir, exist_ok=True)

        for i, rec in enumerate(tqdm(recordings[:20], desc=f"⬇️ Downloading {species_name}")):  # limit to 20
            file_url = rec.get("file", "")

            if not file_url.startswith("https://"):
                print(f"⚠️ Skipping empty or invalid URL for {species_name} sample {i+1}")
                continue

            filename = f"{species_name.replace(' ', '_')}_{i+1}.wav"
            filepath = os.path.join(species_dir, filename)

            if os.path.exists(filepath):
                continue  # ✅ Skip already downloaded file

            success = False
            for attempt in range(3):  # Retry up to 3 times
                try:
                    wav = requests.get(file_url, timeout=10)
                    if wav.status_code == 200:
                        with open(filepath, "wb") as f:
                            f.write(wav.content)
                        success = True
                        break
                    elif wav.status_code in [403, 503]:
                        print(f"⏳ Retry {attempt+1}/3 for {file_url} (status {wav.status_code})")
                        time.sleep(2)
                    else:
                        print(f"❌ HTTP error: {wav.status_code} for {file_url}")
                        break
                except Exception as e:
                    print(f"⚠️ Error on attempt {attempt+1} for {file_url}: {e}")
                    time.sleep(2)

            if not success:
                print(f"❌ Failed to download after retries: {file_url}")

            time.sleep(1)  # Be polite to the server

    except Exception as e:
        print(f"❌ Error for {species_name}: {e}")

# Loop through each species
for species in df["Scientific_Name"].unique():
    download_wav_files(species)

print("\n✅ Download completed!")
