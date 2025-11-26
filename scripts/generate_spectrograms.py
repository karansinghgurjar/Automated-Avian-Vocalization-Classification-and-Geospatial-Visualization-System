# scripts/generate_spectrograms.py

import os
import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

input_dir = "xeno_wav_data"
output_dir = "spec_data"

os.makedirs(output_dir, exist_ok=True)

for species in os.listdir(input_dir):
    species_input_path = os.path.join(input_dir, species)
    species_output_path = os.path.join(output_dir, species)
    os.makedirs(species_output_path, exist_ok=True)

    for file in os.listdir(species_input_path):
        if file.endswith(".wav"):
            input_path = os.path.join(species_input_path, file)

            # ✅ Clean filename: replace spaces and dashes
            clean_name = file.replace(".wav", "").replace(" ", "_").replace("-", "_")
            output_path = os.path.join(species_output_path, clean_name + ".png")

            try:
                y, sr = librosa.load(input_path, sr=None)
                if len(y) < sr:  # Skip too-short audio
                    print(f"⚠️ Skipping short file: {input_path}")
                    continue

                S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
                S_dB = librosa.power_to_db(S, ref=np.max)

                plt.figure(figsize=(2.24, 2.24), dpi=100)
                plt.axis('off')
                librosa.display.specshow(S_dB, sr=sr, cmap='magma')
                plt.tight_layout(pad=0)
                plt.savefig(output_path, bbox_inches='tight', pad_inches=0)
                plt.close()

                print(f"✅ Saved spectrogram: {output_path}")
            except Exception as e:
                print(f"❌ Error processing {input_path}: {e}")
