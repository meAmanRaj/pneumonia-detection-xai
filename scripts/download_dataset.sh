#!/usr/bin/env bash
# Dataset Download Script: Chest X-Ray Images (Pneumonia)
# Kaggle Dataset: paultimothymooney/chest-xray-pneumonia

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
DATA_DIR="$PROJECT_ROOT/data"

mkdir -p "$DATA_DIR"
cd "$DATA_DIR"

echo "=========================================================="
echo "Downloading Chest X-Ray (Pneumonia) Dataset from Kaggle..."
echo "=========================================================="

if command -v kaggle >/dev/null 2>&1; then
    echo "Found kaggle CLI. Downloading dataset..."
    kaggle datasets download -d paultimothymooney/chest-xray-pneumonia -p "$DATA_DIR"
    echo "Extracting archive..."
    unzip -q "$DATA_DIR/chest-xray-pneumonia.zip" -d "$DATA_DIR"
    # Normalize folder name if extracted as chest_xray
    echo "Dataset ready in $DATA_DIR/chest_xray"
else
    echo "Kaggle CLI not found or credentials not set."
    echo "Options:"
    echo "1. Run pip install kaggle, set up ~/.kaggle/kaggle.json, and rerun this script."
    echo "2. Or manually download from: https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia"
    echo "   and extract the 'chest_xray' folder into: $DATA_DIR/"
    echo "3. Or run the Google Colab notebook in notebooks/pneumonia_detection_colab.ipynb (auto-downloads in Colab)."
fi
