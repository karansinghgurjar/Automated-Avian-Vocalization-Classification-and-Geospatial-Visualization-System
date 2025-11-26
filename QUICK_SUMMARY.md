# Quick Summary: Essential Files for GitHub

## 🎯 Critical Files (Must Upload)

### For App to Run:
1. **`app.py`** - Flask web application
2. **`models/audio_classifier.py`** - Model architecture
3. **`models/saved/audio_classifier_resnet18.pth`** - Trained model (45.2 MB) ⚠️
4. **`models/saved/species_locations.json`** - Species data (16.3 MB)
5. **`templates/index.html`** - Web UI
6. **`static/species_images/*.webp`** - Species images (43 files, 1.1 MB)
7. **`requirements.txt`** - Dependencies

### All Python Scripts:
- All `.py` files in root directory
- All `.py` files in `scripts/` directory
- All `.py` files in `models/` directory

### Configuration Files:
- `*.csv` - Species lists
- `*.txt` - Species metadata
- `*.json` - Configuration data
- `.gitignore`
- `WARP.md`

## 📊 Size Breakdown

| Component | Size |
|-----------|------|
| Python Source Code | ~0.1 MB |
| JSON Data Files | ~16.3 MB |
| Species Images | ~1.1 MB |
| HTML Maps (optional) | ~0.7 MB |
| CSV/Text Files | ~0.2 MB |
| **Trained Model** | **45.2 MB** ⚠️ |
| **TOTAL** | **~63.6 MB** |

## ⚠️ Important: Model File

The file `models/saved/audio_classifier_resnet18.pth` (45.2 MB) is **REQUIRED** but currently ignored by `.gitignore`.

### Solution: Use Git LFS
```bash
git lfs install
git lfs track "models/saved/*.pth"
git add .gitattributes
git add models/saved/audio_classifier_resnet18.pth
```

## ❌ Do NOT Upload

- `data/`, `spec_data/`, `xeno_wav_data/` - Training data (too large)
- `outputs/`, `results/`, `evaluation/` - Generated outputs
- `__pycache__/`, `*.pyc` - Python cache
- `*.wav`, `*.mp3` - Audio files
- `*.png`, `*.jpg` (except species images) - Generated images
- `.venv/`, `venv/` - Virtual environments

## ✅ Complete File List

See `ESSENTIAL_FILES_FOR_GITHUB.md` for the complete detailed list.

