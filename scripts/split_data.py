import os
import random
import shutil

input_base = "spec_data"
output_base = "data"
train_ratio = 0.8

# 🧹 Clean & Create output folders
for split in ['train', 'test']:
    split_path = os.path.join(output_base, split)
    if os.path.exists(split_path):
        shutil.rmtree(split_path)
    os.makedirs(split_path)

# 🔁 For each class (species)
for species in os.listdir(input_base):
    species_path = os.path.join(input_base, species)
    if not os.path.isdir(species_path):
        continue

    images = [f for f in os.listdir(species_path) if f.endswith(".png")]
    random.shuffle(images)

    split_idx = int(train_ratio * len(images))
    train_images = images[:split_idx]
    test_images = images[split_idx:]

    # Create species dirs in both splits
    for split in ['train', 'test']:
        split_species_dir = os.path.join(output_base, split, species)
        os.makedirs(split_species_dir, exist_ok=True)

    # Copy files
    for img in train_images:
        shutil.copy(os.path.join(species_path, img),
                    os.path.join(output_base, 'train', species, img))

    for img in test_images:
        shutil.copy(os.path.join(species_path, img),
                    os.path.join(output_base, 'test', species, img))

print("✅ Train–test split completed!")
