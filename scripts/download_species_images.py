import os
import json
from icrawler.builtin import GoogleImageCrawler

# Paths
json_path = "models/saved/species_locations.json"
output_dir = "species_images"
os.makedirs(output_dir, exist_ok=True)

# Load species list
with open(json_path, "r") as f:
    species_data = json.load(f)

downloaded = 0
skipped = 0

# Download image for each species
for species in species_data.keys():
    species_name = species.replace("_", " ")
    save_path = os.path.join(output_dir, f"{species}.jpg")

    if os.path.exists(save_path):
        print(f"✅ Already exists: {species}")
        skipped += 1
        continue

    print(f"🔍 Downloading image for: {species_name}")
    try:
        crawler = GoogleImageCrawler(storage={"root_dir": output_dir})
        crawler.crawl(keyword=f"{species_name} bird", max_num=1,
                      file_idx_offset=downloaded,
                      overwrite=True,
                      filters={"type": "photo"})
        
        # Rename downloaded file to match species
        for fname in os.listdir(output_dir):
            if fname.startswith("000001."):
                os.rename(os.path.join(output_dir, fname), save_path)
                break

        downloaded += 1
        print(f"🖼️ Saved: {save_path}")

    except Exception as e:
        print(f"⚠️ Failed to download {species}: {e}")

print(f"\n🎉 Finished! {downloaded} images downloaded, {skipped} skipped.")
