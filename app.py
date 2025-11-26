import os
import uuid
import json
import torch
import librosa
import numpy as np
import folium
import librosa.display
import matplotlib.pyplot as plt

from flask import Flask, request, render_template
from torchvision import transforms
from PIL import Image
from models.audio_classifier import AudioClassifier

app = Flask(__name__)

# Load species location data
with open("models/saved/species_locations.json", "r") as f:
    species_locations = json.load(f)

# Load trained model
model_path = "models/saved/audio_classifier_resnet18.pth"
num_classes = len(species_locations)
model = AudioClassifier(num_classes=num_classes)
model.load_state_dict(torch.load(model_path, map_location=torch.device('cpu')))
model.eval()

# Define image transforms
transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    map_file = None
    species_img = None
    audio_url = None

    if request.method == 'POST':
        file = request.files['audio']
        if file:
            filename = str(uuid.uuid4()) + ".wav"
            upload_path = os.path.join("static", "uploads", filename)
            file.save(upload_path)

            # Generate spectrogram
            y, sr = librosa.load(upload_path, sr=None)
            S = librosa.feature.melspectrogram(y=y, sr=sr)
            S_DB = librosa.power_to_db(S, ref=np.max)

            spec_img_name = filename.replace(".wav", ".png")
            spec_img_path = os.path.join("static", "spectrograms", spec_img_name)
            plt.figure(figsize=(3, 3))
            librosa.display.specshow(S_DB, sr=sr)
            plt.axis('off')
            plt.savefig(spec_img_path, bbox_inches='tight', pad_inches=0)
            plt.close()

            # Prediction
            img = Image.open(spec_img_path).convert("RGB")
            input_tensor = transform(img).unsqueeze(0)
            with torch.no_grad():
                output = model(input_tensor)
                pred_class_idx = output.argmax().item()
                prediction = list(species_locations.keys())[pred_class_idx]

            # Species image
            species_img = f"/static/species_images/{prediction}.jpg"

            # Map
            coords = species_locations.get(prediction)
            if coords:
                lat, lng = coords[0]['lat'], coords[0]['lng']
                fmap = folium.Map(location=[lat, lng], zoom_start=4)
                for pt in coords:
                    folium.CircleMarker(
                        [pt["lat"], pt["lng"]],
                        radius=5,
                        color='blue',
                        fill=True
                    ).add_to(fmap)
                map_file = f"static/maps/{prediction}.html"
                fmap.save(map_file)

            # Audio playback path
            audio_url = f"/static/uploads/{filename}"

    return render_template("index.html",
                           prediction=prediction,
                           map_file=map_file,
                           species_img=species_img,
                           audio_url=audio_url)

if __name__ == '__main__':
    os.makedirs("static/uploads", exist_ok=True)
    os.makedirs("static/spectrograms", exist_ok=True)
    os.makedirs("static/maps", exist_ok=True)
    os.makedirs("static/species_images", exist_ok=True)
    app.run(debug=True)
