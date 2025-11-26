#!/usr/bin/env python3
"""
Script to verify all essential files are present for GitHub upload.
Run this before committing to ensure nothing is missing.
"""

import os
from pathlib import Path

# Essential files that MUST be present
ESSENTIAL_FILES = {
    # Core application
    "app.py",
    "templates/index.html",
    "models/audio_classifier.py",
    "requirements.txt",
    ".gitignore",
    
    # Model files (critical)
    "models/saved/audio_classifier_resnet18.pth",
    "models/saved/species_locations.json",
    "models/saved/trained_species.txt",
    
    # Configuration
    "india_bird_species_curated.csv",
}

# Important directories that should have files
IMPORTANT_DIRS = {
    "scripts/": "Python scripts",
    "static/species_images/": "Species images",
    "models/": "Model definitions",
}

# Files that should NOT be present (in .gitignore)
EXCLUDED_PATTERNS = [
    "__pycache__",
    ".pyc",
    ".pth",  # Except the one in models/saved/
    ".wav",
    ".mp3",
    "data/",
    "spec_data/",
    "xeno_wav_data/",
    "outputs/",
    "results/",
    "evaluation/",
    ".venv",
    "venv",
]

def check_file_exists(filepath):
    """Check if a file exists."""
    exists = os.path.exists(filepath)
    if exists:
        size = os.path.getsize(filepath) / (1024 * 1024)  # MB
        return True, size
    return False, 0

def check_directory(dirpath, description):
    """Check if directory exists and has files."""
    if not os.path.exists(dirpath):
        return False, 0, []
    
    files = []
    for root, dirs, filenames in os.walk(dirpath):
        for filename in filenames:
            if not any(pattern in os.path.join(root, filename) for pattern in EXCLUDED_PATTERNS):
                files.append(os.path.join(root, filename))
    
    total_size = sum(os.path.getsize(f) for f in files) / (1024 * 1024)  # MB
    return True, total_size, files

def main():
    print("=" * 60)
    print("ESSENTIAL FILES VERIFICATION")
    print("=" * 60)
    print()
    
    missing_files = []
    present_files = []
    total_size = 0
    
    # Check essential files
    print("Checking essential files...")
    for filepath in ESSENTIAL_FILES:
        exists, size = check_file_exists(filepath)
        if exists:
            print(f"  ✅ {filepath} ({size:.2f} MB)")
            present_files.append(filepath)
            total_size += size
        else:
            print(f"  ❌ MISSING: {filepath}")
            missing_files.append(filepath)
    
    print()
    
    # Check important directories
    print("Checking important directories...")
    for dirpath, description in IMPORTANT_DIRS.items():
        exists, size, files = check_directory(dirpath, description)
        if exists:
            print(f"  ✅ {dirpath} - {len(files)} files ({size:.2f} MB) - {description}")
            total_size += size
        else:
            print(f"  ⚠️  {dirpath} - {description} (directory not found)")
    
    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Total size: {total_size:.2f} MB")
    print(f"Present files: {len(present_files)}/{len(ESSENTIAL_FILES)}")
    
    if missing_files:
        print()
        print("⚠️  MISSING FILES:")
        for filepath in missing_files:
            print(f"  - {filepath}")
        print()
        print("❌ Repository is NOT ready for upload!")
        return False
    else:
        print()
        print("✅ All essential files are present!")
        print("✅ Repository is ready for upload!")
        return True

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)

