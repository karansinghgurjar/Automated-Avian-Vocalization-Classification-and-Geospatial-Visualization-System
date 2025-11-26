# scripts/live_inference.py

import os
import sys
import torch
import torchaudio
import sounddevice as sd
import scipy.io.wavfile as wav
import torchvision.transforms as transforms
from PIL import Image
import matplotlib.pyplot as plt

# 📦 Add the project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models.audio_classifier import AudioClassifier

# 🔧 Config
DURATION = 10  # seconds
SAMPLE_RATE = 16000
MODEL_PATH = 'outputs/best_model.pth'  # Ensure this file exists
CLASSES = [
    'indian_peafowl', 'common_myna', 'coppersmith_barbet', 'asian_koel',
    'red_vented_bulbul', 'jungle_babbler', 'indian_cuckoo', 'malabar_thrush'
    # Only 8 species are listed here
]

def record_audio(filename="live.wav"):
    print("🎙️ Recording...")
    try:
        audio = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
        sd.wait()
        wav.write(filename, SAMPLE_RATE, audio)
        print("✅ Audio recorded")
    except Exception as e:
        print(f"❌ Audio recording failed: {e}")

def generate_spectrogram(wav_path="live.wav", spec_path="live_spec.png"):
    waveform, sr = torchaudio.load(wav_path)
    transform = torchaudio.transforms.MelSpectrogram(sample_rate=sr, n_mels=128)
    mel_spec = transform(waveform)
    log_mel_spec = torchaudio.functional.amplitude_to_DB(mel_spec, multiplier=10.0, amin=1e-10, db_multiplier=0)

    spec_np = log_mel_spec[0].numpy()

    plt.figure(figsize=(4, 4))
    plt.imshow(spec_np, origin='lower', aspect='auto', cmap='inferno')
    plt.axis('off')
    plt.savefig(spec_path, bbox_inches='tight', pad_inches=0)
    plt.close()
    print("📸 Spectrogram generated")

def predict(spec_path="live_spec.png"):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    # ✅ Use correct number of classes
    model = AudioClassifier(num_classes=8).to(device)
    model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
    model.eval()

    transform = transforms.Compose([
        transforms.Grayscale(num_output_channels=1),  # Ensure 1-channel input
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
    ])

    image = Image.open(spec_path)
    image = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        output = model(image)
        _, predicted = torch.max(output, 1)
        predicted_class = CLASSES[predicted.item()]

    print(f"🔍 Predicted Class: **{predicted_class}**")

if __name__ == "__main__":
    record_audio()
    generate_spectrogram()
    predict()
