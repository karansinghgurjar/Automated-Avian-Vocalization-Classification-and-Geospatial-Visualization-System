import os
import random
import shutil

input_base = "spec_data"
output_base = "data"
train_ratio = 0.8
min_images_required = 2  # Minimum images required to keep the class

# Step 1: Clean and recreate train/test folders
for split in ['train', 'test']:
    split_path = os.path.join(output_base, split)
    if os.path.exists(split_path):
        shutil.rmtree(split_path)
    os.makedirs(split_path)

skipped_classes = []

# Step 2: Go through each species
for species in os.listdir(input_base):
    species_path = os.path.join(input_base, species)
    if not os.path.isdir(species_path):
        continue

    images = [f for f in os.listdir(species_path) if f.lower().endswith(".png")]
    if len(images) < min_images_required:
        skipped_classes.append(species)
        continue  # Skip species with fewer than 2 images

    random.shuffle(images)
    split_idx = int(train_ratio * len(images))
    train_images = images[:split_idx]
    test_images = images[split_idx:]

    # Create class folders
    for split in ['train', 'test']:
        split_species_dir = os.path.join(output_base, split, species)
        os.makedirs(split_species_dir, exist_ok=True)

    # Copy files
    for img in train_images:
        src = os.path.join(species_path, img)
        dst = os.path.join(output_base, 'train', species, img)
        shutil.copy2(src, dst)

    for img in test_images:
        src = os.path.join(species_path, img)
        dst = os.path.join(output_base, 'test', species, img)
        shutil.copy2(src, dst)

print("✅ Train-test split completed successfully!")
print(f"❌ Skipped {len(skipped_classes)} classes due to insufficient samples (<{min_images_required})")
