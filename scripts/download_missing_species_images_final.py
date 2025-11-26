import os
from icrawler.builtin import GoogleImageCrawler

# List of species still missing images
missing_species = [
    "Certhia_nipalensis",
    "Spizixos_canifrons",
    "Surniculus_lugubris",
    "Trochalopteron_virgatum",
    "Yungipicus_canicapillus"
]

output_dir = "species_images"
os.makedirs(output_dir, exist_ok=True)

for species in missing_species:
    img_filename = f"{species}.jpg"
    img_path = os.path.join(output_dir, img_filename)

    if os.path.exists(img_path):
        print(f"✅ Already exists: {img_filename}")
        continue

    try:
        print(f"🔍 Downloading: {species}")
        crawler = GoogleImageCrawler(storage={"root_dir": output_dir})
        crawler.crawl(keyword=species.replace("_", " ") + " bird", max_num=1, min_size=(200, 200))
        
        # Rename first downloaded image to correct species name
        for file in os.listdir(output_dir):
            if file.lower().startswith("000001"):
                old_path = os.path.join(output_dir, file)
                os.rename(old_path, img_path)
                break

    except Exception as e:
        print(f"⚠️ Failed to download {species}: {e}")

print("\n🎉 Done downloading missing images!")
