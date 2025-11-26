# scripts/models/cnn14_pretrained.py

import torch
import torch.nn as nn
from panns_inference import AudioTagging

class CNN14BirdClassifier(nn.Module):
    def __init__(self, num_classes):
        super(CNN14BirdClassifier, self).__init__()
        self.model = AudioTagging(checkpoint_path=None)  # uses default pretrained CNN14
        self.model.eval()  # Freeze pretrained layers
        for param in self.model.parameters():
            param.requires_grad = False

        # Replace final classifier
        self.classifier = nn.Sequential(
            nn.Linear(2048, 1024),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(1024, num_classes)
        )

    def forward(self, x):
        with torch.no_grad():
            embedding = self.model.inference(x)['embedding']  # [B, 2048]
        output = self.classifier(embedding)
        return output
