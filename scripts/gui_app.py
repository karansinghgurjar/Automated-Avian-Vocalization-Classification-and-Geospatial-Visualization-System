# scripts/gui_app.py
import os
import torch
import librosa
import librosa.display
import numpy as np
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
import folium
import webbrowser
import json
from torchvision import transforms
from models.audio_classifier import AudioClassifier

# Paths
MODEL_PATH = "models/saved/audio_classifier_resnet18.pth"
LOCATION_PATH = "models/saved/species_locations.json"
SPECIES_IMG_DIR = "species_images/"

# Load model
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
with open(LOCATION_PATH, "r") as f:
    species_locations = json.load(f)

classes = list(species_locations.keys())  # Only species with locations
model = AudioClassifier(num_classes=len(classes))
model.load_state_dict(torch.load(MODEL_PATH, map_location=device))
model.to(device)
model.eval()

# Transform
transform = transforms.Compose([
    transforms.Grayscale(1),
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

# GUI Setup
app = tk.Tk()
app.title("Eco-Sound Species Classifier")
app.geometry("800x600")

label_result = tk.Label(app, text="Upload a .wav file to classify", font=("Arial", 16))
label_result.pack(pady=10)

canvas = tk.Canvas(app, width=224, height=224)
canvas.pack()

img_label = tk.Label(app)
img_label.pack(pady=5)

def classify_audio(filepath):
    # Convert audio to mel-spectrogram
    y, sr = librosa.load(filepath, sr=None)
    S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128)
    S_DB = librosa.power_to_db(S, ref=np.max)

    # Save spectrogram image
    plt.figure(figsize=(3, 3))
    librosa.display.specshow(S_DB, sr=sr, x_axis='time', y_axis='mel')
    plt.axis('off')
    plt.tight_layout()
    spec_path = "temp_spec.png"
    plt.savefig(spec_path, bbox_inches='tight', pad_inches=0)
    plt.close()

    # Load and transform
    image = Image.open(spec_path).convert("L")
    image = transform(image).unsqueeze(0).to(device)

    # Predict
    with torch.no_grad():
        output = model(image)
        _, predicted = torch.max(output, 1)
        species = classes[predicted.item()]
        return species

def show_map(species):
    points = species_locations.get(species)
    if not points:
        print(f"No map data for {species}")
        return

    m = folium.Map(location=[points[0]['lat'], points[0]['lng']], zoom_start=4)
    for pt in points:
        folium.CircleMarker(location=[pt["lat"], pt["lng"]],
                            radius=4, color="blue", fill=True).add_to(m)

    map_path = f"outputs/{species}_map.html"
    m.save(map_path)
    webbrowser.open(map_path)

def show_species_image(species):
    img_path = os.path.join(SPECIES_IMG_DIR, f"{species}.jpg")
    if not os.path.exists(img_path):
        img_label.config(image="", text="Species image not found")
        return

    img = Image.open(img_path).resize((224, 224))
    img_tk = ImageTk.PhotoImage(img)
    img_label.img = img_tk
    img_label.config(image=img_tk)

def handle_upload():
    file_path = filedialog.askopenfilename(filetypes=[("WAV files", "*.wav")])
    if not file_path:
        return

    species = classify_audio(file_path)
    label_result.config(text=f"🎙 Predicted: {species.replace('_', ' ')}")

    show_species_image(species)
    show_map(species)

btn_upload = tk.Button(app, text="Upload .wav File", command=handle_upload, font=("Arial", 14))
btn_upload.pack(pady=20)

app.mainloop()
