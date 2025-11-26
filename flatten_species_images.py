import os
import shutil

base_dir = "species_images"

# Traverse all subdirectories in species_images/
for species_folder in os.listdir(base_dir):
    species_path = os.path.join(base_dir, species_folder)
    
    if os.path.isdir(species_path):
        # Look for any image file inside
        for file in os.listdir(species_path):
            if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                src = os.path.join(species_path, file)
                ext = os.path.splitext(file)[1]
                dst = os.path.join(base_dir, f"{species_folder}{ext}")

                # Move and rename
                try:
                    shutil.move(src, dst)
                    print(f"✅ Moved: {species_folder}/{file} → {dst}")
                except Exception as e:
                    print(f"⚠️ Failed to move {src}: {e}")

        # Optionally remove the now-empty folder
        try:
            os.rmdir(species_path)
        except OSError:
            print(f"📁 Not empty or couldn't remove: {species_path}")

print("\n🎉 All species images moved to species_images/")
