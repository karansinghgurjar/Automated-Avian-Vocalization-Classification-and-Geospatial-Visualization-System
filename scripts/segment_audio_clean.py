from pydub import AudioSegment
import os

# Paths
input_audio = "data/raw_long_audio/long_audio.mp3"  # MP3 input file
output_dir = "data/segmented_audio/unfiltered"
os.makedirs(output_dir, exist_ok=True)

# Load audio (auto-detects MP3)
audio = AudioSegment.from_file(input_audio)

# Segment length in milliseconds
segment_length_ms = 5000  # 5 seconds

# Calculate total number of full segments
total_segments = len(audio) // segment_length_ms

# Segment and export
for i in range(total_segments):
    start = i * segment_length_ms
    end = start + segment_length_ms
    segment = audio[start:end]
    out_path = os.path.join(output_dir, f"segment_{i:03d}.wav")
    segment.export(out_path, format="wav")
    print(f"✅ Saved: {out_path}")

print(f"\n🎉 Done! {total_segments} segments created in {output_dir}")
