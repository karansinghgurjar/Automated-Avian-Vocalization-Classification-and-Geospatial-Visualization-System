import os
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import torch
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from PIL import Image
from tqdm import tqdm
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    top_k_accuracy_score, classification_report, confusion_matrix
)
from torchvision import transforms
import json

from models.audio_classifier import AudioClassifier

# ---------------- Configuration ----------------
test_dir = "data/test"
model_path = "models/saved/audio_classifier_resnet18.pth"
json_path = "models/saved/species_locations.json"
output_dir = "evaluation"
os.makedirs(output_dir, exist_ok=True)

# ---------------- Load Species List ----------------
with open(json_path, "r") as f:
    species_list = list(json.load(f).keys())

num_classes = len(species_list)
class_to_idx = {cls: idx for idx, cls in enumerate(species_list)}
idx_to_class = {idx: cls for cls, idx in class_to_idx.items()}

# ---------------- Load Model ----------------
model = AudioClassifier(num_classes=num_classes)
model.load_state_dict(torch.load(model_path, map_location=torch.device("cpu")))
model.eval()

transform = transforms.Compose([
    transforms.Grayscale(num_output_channels=1),
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])

# ---------------- Evaluation Loop ----------------
y_true, y_pred, y_scores = [], [], []

print("🔍 Evaluating...")

for cls in tqdm(os.listdir(test_dir)):
    cls_path = os.path.join(test_dir, cls)
    if not os.path.isdir(cls_path) or cls not in class_to_idx:
        continue

    for file in os.listdir(cls_path):
        if not file.endswith(".png"):
            continue

        img_path = os.path.join(cls_path, file)
        img = Image.open(img_path).convert("RGB")
        input_tensor = transform(img).unsqueeze(0)

        with torch.no_grad():
            output = model(input_tensor)
            probs = torch.softmax(output, dim=1).numpy()[0]

        pred_idx = np.argmax(probs)
        y_pred.append(pred_idx)
        y_true.append(class_to_idx[cls])
        y_scores.append(probs)

# ---------------- Compute Metrics ----------------
y_scores = np.array(y_scores)

top1 = accuracy_score(y_true, y_pred)
top5 = top_k_accuracy_score(y_true, y_scores, k=5)
precision = precision_score(y_true, y_pred, average="macro", zero_division=0)
recall = recall_score(y_true, y_pred, average="macro", zero_division=0)
f1 = f1_score(y_true, y_pred, average="macro", zero_division=0)

# ---------------- Save Metrics ----------------
print("\n Evaluation Results:")
print(f"Top-1 Accuracy      : {top1*100:.2f}%")
print(f"Top-5 Accuracy      : {top5*100:.2f}%")
print(f"Average Precision   : {precision:.2f}")
print(f"Average Recall      : {recall:.2f}")
print(f"Average F1-Score    : {f1:.2f}")

with open(os.path.join(output_dir, "classification_report.txt"), "w") as f:
    report = classification_report(
        y_true, y_pred, target_names=[idx_to_class[i] for i in range(num_classes)],
        digits=3, zero_division=0
    )
    f.write(" Classification Report\n")
    f.write(report)
    f.write("\n\n Metrics Summary\n")
    f.write(f"Top-1 Accuracy: {top1*100:.2f}%\n")
    f.write(f"Top-5 Accuracy: {top5*100:.2f}%\n")
    f.write(f"Average Precision: {precision:.2f}\n")
    f.write(f"Average Recall: {recall:.2f}\n")
    f.write(f"Average F1-Score: {f1:.2f}\n")

print("📄 Saved classification report to:", os.path.join(output_dir, "classification_report.txt"))

# ---------------- Confusion Matrix ----------------
print("🌀 Generating confusion matrix...")

cm = confusion_matrix(y_true, y_pred)
plt.figure(figsize=(16, 14))
sns.heatmap(cm, cmap="Blues", xticklabels=False, yticklabels=False)
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.savefig(os.path.join(output_dir, "confusion_matrix.png"))
plt.close()

print("🖼️ Confusion matrix saved to:", os.path.join(output_dir, "confusion_matrix.png"))
