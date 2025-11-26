# models/audio_classifier.py

import torch
import torch.nn as nn
from torchvision import models

class AudioClassifier(nn.Module):
    def __init__(self, num_classes: int):
        super(AudioClassifier, self).__init__()

        # ✅ Load pretrained ResNet18
        self.resnet = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)

        # ✅ Adapt input conv layer for single-channel spectrograms
        self.resnet.conv1 = nn.Conv2d(
            in_channels=1,  # Spectrograms are grayscale (1-channel)
            out_channels=64,
            kernel_size=7,
            stride=2,
            padding=3,
            bias=False
        )

        # ✅ Replace the final fully-connected layer
        self.resnet.fc = nn.Linear(self.resnet.fc.in_features, num_classes)

    def forward(self, x):
        return self.resnet(x)
