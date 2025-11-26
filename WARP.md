# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is an **Eco-Sound Bird Species Classification System** - a deep learning project that identifies Indian bird species from audio recordings. The system combines audio processing, computer vision, and web interfaces to provide real-time bird species identification with geographic mapping.

## Architecture Overview

### Core Components
- **Audio Processing Pipeline**: Converts WAV audio to mel-spectrograms using librosa
- **CNN Classifier**: ResNet18-based model adapted for single-channel spectrogram images
- **Species Mapping**: Geographic location data for identified species with interactive maps
- **Multi-Interface System**: Flask web app, Tkinter GUI, and live inference capabilities

### Data Flow
1. Audio input (WAV files) → Mel-spectrogram generation → CNN prediction → Species identification → Geographic mapping
2. Training data sourced from Xeno-Canto API with curated Indian bird species list
3. BirdNET-Analyzer integration for additional species validation

### Key Directories
- `models/` - Contains AudioClassifier class and saved model weights
- `scripts/` - Data processing, training, evaluation, and GUI applications
- `outputs/` - Model weights, training curves, and generated maps
- `static/` - Web app assets (uploads, spectrograms, species images, maps)

## Essential Development Commands

### Environment Setup
```bash
pip install -r requirements.txt
```

### Data Collection & Processing
```bash
# Download audio data from Xeno-Canto
python scripts/download_xeno_canto.py

# Generate spectrograms from audio files
python scripts/generate_spectrograms.py

# Clean up spectrogram data
python scripts/cleanup_spec_data.py
```

### Model Training & Evaluation
```bash
# Train the audio classifier
python scripts/train_model.py

# Evaluate model performance
python scripts/evaluate_model.py

# View results in evaluation/ directory
```

### Running Applications
```bash
# Flask web application
python app.py
# Access at http://localhost:5000

# Desktop GUI application
python scripts/gui_app.py

# Live audio inference (requires microphone)
python scripts/live_inference.py
```

### Species Data Management
```bash
# Identify migratory species using GBIF API
python identify_migratory_species.py

# Download species images
python scripts/download_species_images.py

# Fetch geographic locations for species
python scripts/fetch_species_locations.py
```

## Model Architecture Details

The `AudioClassifier` uses a modified ResNet18:
- Input: Single-channel mel-spectrograms (224x224)
- Modified conv1 layer for grayscale input (1 channel instead of 3)
- Final FC layer adapted for number of species classes
- Pretrained weights from ImageNet with transfer learning

Training expects spectrograms in `spec_data/` directory organized by species folders.

## Data Sources

- **Audio**: Xeno-Canto database via API
- **Species List**: Curated from `india_bird_species_curated.csv`
- **Geographic Data**: GBIF API for species locations
- **Migratory Status**: GBIF API with rule-based classification

## Key Files for Inference

- `models/saved/audio_classifier_resnet18.pth` - Trained model weights
- `models/saved/species_locations.json` - Geographic coordinates for species
- `outputs/class_mapping.json` - Species index mapping

## BirdNET Integration

The project includes BirdNET-Analyzer integration for comparison and validation of predictions through the `BirdNET-Analyzer` directory.

## Development Notes

- Audio files must be WAV format for processing
- Spectrograms are generated at 224x224 resolution for model compatibility  
- Web app automatically creates required static directories on startup
- Live inference requires microphone access and real-time audio processing
- Geographic maps are generated using Folium and saved as HTML files
