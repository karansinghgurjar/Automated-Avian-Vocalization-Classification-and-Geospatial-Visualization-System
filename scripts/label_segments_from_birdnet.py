import os
import pandas as pd
import shutil

# Paths
csv_dir = 'data/segmented_audio/long_audio_filtered_output'
audio_dir = 'data/segmented_audio/long_audio_filtered'
output_dir = 'data/labeled_audio'

os.makedirs(output_dir, exist_ok=True)

for csv_file in os.listdir(csv_dir):
    if not csv_file.endswith('.csv'):
        continue

    csv_path = os.path.join(csv_dir, csv_file)

    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"⚠️ Failed to read {csv_file}: {e}")
        continue

    # Normalize column names
    df.columns = [col.strip().lower() for col in df.columns]
    required = ["common name", "confidence", "file"]

    if df.empty or not all(col in df.columns for col in required):
        print(f"⚠️ Skipping {csv_file}: Missing required columns or emptyy.")
        continue

    # Get top prediction
    top = df.sort_values(by="confidence", ascending=False).iloc[0]
    label = top["common name"].strip().replace(" ", "_").lower()

    if label in ["nocall", ""]:
        print(f"⚠️ Skipping {csv_file}: No valid bird prediction.")
        continue

    # Get audio file from 'file' column
    wav_file = top["file"].strip()
    wav_path = os.path.join(audio_dir, wav_file)

    if os.path.exists(wav_path):
        species_dir = os.path.join(output_dir, label)
        os.makedirs(species_dir, exist_ok=True)

        new_name = f"{label}_{wav_file}"
        new_path = os.path.join(species_dir, new_name)

        shutil.copy(wav_path, new_path)
        print(f"✅ Labeled: {wav_file} → {species_dir}/{new_name}")
    else:
        print(f"❌ Missing audio file for: {wav_file} (from {csv_file})")
