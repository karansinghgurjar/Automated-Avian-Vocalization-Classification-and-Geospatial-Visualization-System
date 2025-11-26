import os
from pydub import AudioSegment
import ffmpeg

# 📁 Base input and output directories
input_base = "xeno_data"
output_base = "xeno_wav_data"

# ✅ Create the output base directory if not exist
os.makedirs(output_base, exist_ok=True)

# ⚙️ Function to check if MP3 is valid using ffmpeg
def is_valid_mp3(file_path):
    try:
        info = ffmpeg.probe(file_path)
        return any(stream['codec_type'] == 'audio' for stream in info['streams'])
    except ffmpeg.Error:
        return False

# 🔁 Function to convert all MP3 files in all subfolders
def convert_all_mp3_to_wav():
    for species_folder in os.listdir(input_base):
        species_input_path = os.path.join(input_base, species_folder)
        species_output_path = os.path.join(output_base, species_folder)
        os.makedirs(species_output_path, exist_ok=True)

        if not os.path.isdir(species_input_path):
            continue

        for filename in os.listdir(species_input_path):
            if filename.endswith(".mp3"):
                mp3_path = os.path.join(species_input_path, filename)
                wav_filename = filename.replace(".mp3", ".wav")
                wav_path = os.path.join(species_output_path, wav_filename)

                # 🛑 Skip small files
                if os.path.getsize(mp3_path) < 1024:
                    print(f"⚠️ Skipping tiny/corrupt file: {mp3_path}")
                    continue

                # 🔍 Skip invalid files using probe
                if not is_valid_mp3(mp3_path):
                    print(f"❌ Skipping invalid audio file: {mp3_path}")
                    continue

                # ✅ Try converting
                try:
                    sound = AudioSegment.from_mp3(mp3_path)
                    sound.export(wav_path, format="wav")
                    print(f"✅ Converted: {mp3_path} → {wav_path}")
                except Exception as e:
                    print(f"🚫 Error converting {mp3_path}: {e}")

# 🚀 Run conversion
convert_all_mp3_to_wav()
