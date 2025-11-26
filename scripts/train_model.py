# scripts/train_model.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
from models.audio_classifier import AudioClassifier
from tqdm import tqdm

def train():
    # ⚙️ Configuration
    data_dir = "data"
    batch_size = 16
    epochs = 20
    learning_rate = 0.0001
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    # 🌀 Data Preprocessing
    transform = transforms.Compose([
        transforms.Grayscale(num_output_channels=1),
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize((0.5,), (0.5,))
    ])

    # 📁 Load Dataset
    train_dataset = datasets.ImageFolder(os.path.join(data_dir, "train"), transform=transform)
    test_dataset = datasets.ImageFolder(os.path.join(data_dir, "test"), transform=transform)

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=2)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, num_workers=2)

    # 🧠 Model Init
    num_classes = len(train_dataset.classes)
    model = AudioClassifier(num_classes=num_classes).to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)

    # Save species
    trained_species_path = "models/saved/trained_species.txt"
    os.makedirs(os.path.dirname(trained_species_path), exist_ok=True)
    with open(trained_species_path, "w", encoding="utf-8") as f:
        for species in train_dataset.classes:
            f.write(f"{species}\n")
    print(f"📄 Trained species saved to {trained_species_path}")

    print("🔁 Starting training...")
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0

        progress_bar = tqdm(train_loader, desc=f"📆 Epoch [{epoch+1}/{epochs}]", leave=False)
        for images, labels in progress_bar:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item()
            progress_bar.set_postfix(loss=loss.item())

        avg_loss = running_loss / len(train_loader)

        # 🔎 Validation
        model.eval()
        correct = 0
        total = 0
        with torch.no_grad():
            for images, labels in test_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                _, predicted = torch.max(outputs.data, 1)
                total += labels.size(0)
                correct += (predicted == labels).sum().item()
        val_acc = 100 * correct / total

        print(f"📆 Epoch [{epoch+1}/{epochs}] - Loss: {avg_loss:.4f} | Validation Accuracy: {val_acc:.2f}%")

    # ✅ Final Evaluation
    print("\n🔍 Final Evaluation...")
    class_accuracy = [0] * num_classes
    class_total = [0] * num_classes
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for images, labels in test_loader:
            images, labels = images.to(device), labels.to(device)
            outputs = model(images)
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

            for i in range(len(labels)):
                label = labels[i]
                class_total[label] += 1
                if predicted[i] == label:
                    class_accuracy[label] += 1

    print(f"🎯 Overall Test Accuracy: {100 * correct / total:.2f}%")
    for idx, cls in enumerate(train_dataset.classes):
        if class_total[idx] > 0:
            acc = 100 * class_accuracy[idx] / class_total[idx]
            print(f"📁 Class: {cls:<25} | Accuracy: {acc:.2f}%")

    # 💾 Save Model
    model_path = "models/saved/audio_classifier_resnet18.pth"
    torch.save(model.state_dict(), model_path)
    print(f"\n✅ Model saved to: {model_path}")

if __name__ == '__main__':
    train()
