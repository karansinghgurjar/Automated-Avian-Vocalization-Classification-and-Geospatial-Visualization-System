from pydub import AudioSegment
import os

INPUT_FILE = "data/raw_long_audio/long_indian_bird_mix.wav"
OUTPUT_DIR = "data/segmented_audio/unknown_species"
SEGMENT_DURATION_MS = 10 * 1000  # 10 seconds

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load the full audio file
print("🔄 Loading audio file...")
audio = AudioSegment.from_file(INPUT_FILE)

# Get total length in ms
total_duration = len(audio)
print(f"⏱️ Total Duration: {total_duration/60000:.2f} minutes")

# Split and save segments
print("✂️ Splitting into 10s segments...")
for i in range(0, total_duration, SEGMENT_DURATION_MS):
    segment = audio[i:i+SEGMENT_DURATION_MS]
    segment.export(os.path.join(OUTPUT_DIR, f"part_{i//SEGMENT_DURATION_MS:03}.wav"), format="wav")

print("✅ All segments saved to:", OUTPUT_DIR)
