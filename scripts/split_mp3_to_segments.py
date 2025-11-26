from pydub import AudioSegment
import os

# Settings
INPUT_FILE = os.path.join("data", "raw_long_audio", "long_audio.mp3")
OUTPUT_DIR = os.path.join("data", "segmented_audio", "long_audio_filtered")
SEGMENT_DURATION_MS = 10 * 1000  # 10 seconds
SILENCE_THRESHOLD_DB = -40  # Filter segments quieter than -40 dBFS

# Ensure output folder exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load audio
print("🔄 Loading audio...")
audio = AudioSegment.from_file(INPUT_FILE, format="mp3")
duration = len(audio)
print(f"⏱️ Total duration: {duration / 60000:.2f} minutes")

# Split and filter
print("✂️ Splitting and filtering...")
kept_segments = 0
for i in range(0, duration, SEGMENT_DURATION_MS):
    segment = audio[i:i + SEGMENT_DURATION_MS]
    if segment.dBFS > SILENCE_THRESHOLD_DB:
        segment.export(os.path.join(OUTPUT_DIR, f"segment_{kept_segments:03}.wav"), format="wav")
        kept_segments += 1

print(f"✅ Done! Kept {kept_segments} non-silent segments.")
print(f"📂 Segments saved in: {OUTPUT_DIR}")
