import os, glob
import pandas as pd
from datetime import datetime
from birdnetlib.analyzer import Analyzer
from birdnetlib import Recording

# Paths
INPUT_DIR = "data/segmented_audio/unfiltered"
OUTPUT_CSV = "results/birdnet_predictions.csv"
os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)

# Initialize analyzer
analyzer = Analyzer()
analyzer.load_model()
analyzer.load_labels()

# Config
latitude = 20.5937
longitude = 78.9629
min_conf = 0.7
week = None  # or set week=int if needed
# Or use date:
recording_date = datetime(year=2025, month=7, day=28)

results = []
audio_files = sorted(glob.glob(os.path.join(INPUT_DIR, "*.wav")))
print(f"🔍 Found {len(audio_files)} segments")

for wav in audio_files:
    print(f"🎧 Processing {os.path.basename(wav)}")
    rec = Recording(
        analyzer,
        wav,
        lat=latitude,
        lon=longitude,
        date=recording_date,
        min_conf=min_conf
    )
    rec.analyze()
    for d in rec.detections:
        results.append({
            "file": os.path.basename(wav),
            "start": d["start_time"],
            "end": d["end_time"],
            "scientific": d.get("scientific_name", ""),
            "species": d.get("common_name", ""),
            "confidence": d.get("confidence", 0.0)
        })

# Write output
pd.DataFrame(results).to_csv(OUTPUT_CSV, index=False)
print(f"\n✅ Saved predictions to {OUTPUT_CSV}")
