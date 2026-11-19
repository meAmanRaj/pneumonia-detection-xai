"""
Global Configuration and Hyperparameters.
Defines paths, image resolution, training hyperparameters, and clinical thresholds.
"""

import os
from pathlib import Path

# Base directories
SRC_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SRC_DIR.parent

DATA_DIR = PROJECT_ROOT / "data" / "chest_xray"
TRAIN_DIR = DATA_DIR / "train"
VAL_DIR = DATA_DIR / "val"
TEST_DIR = DATA_DIR / "test"

MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"
LOGS_DIR = PROJECT_ROOT / "logs"
SAMPLE_IMAGES_DIR = PROJECT_ROOT / "sample_images"

# Ensure runtime directories exist
for directory in [DATA_DIR, MODELS_DIR, REPORTS_DIR, LOGS_DIR, SAMPLE_IMAGES_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Image & Preprocessing Specifications
IMAGE_HEIGHT = 224
IMAGE_WIDTH = 224
CHANNELS = 3
IMAGE_SIZE = (IMAGE_HEIGHT, IMAGE_WIDTH)
INPUT_SHAPE = (IMAGE_HEIGHT, IMAGE_WIDTH, CHANNELS)

# Class Label Definitions
CLASS_NAMES = ["NORMAL", "PNEUMONIA"]
CLASS_TO_IDX = {"NORMAL": 0, "PNEUMONIA": 1}
IDX_TO_CLASS = {0: "NORMAL", 1: "PNEUMONIA"}

# Training Hyperparameters
BATCH_SIZE = 32
EPOCHS = 25
LEARNING_RATE = 1e-4
WEIGHT_DECAY = 1e-5
RANDOM_SEED = 42

# Early Stopping & Checkpointing
EARLY_STOPPING_PATIENCE = 6
REDUCE_LR_PATIENCE = 3
REDUCE_LR_FACTOR = 0.2

# Clinical Decision Threshold
# Values < 0.5 prioritize higher recall (fewer missed pneumonia cases)
DEFAULT_THRESHOLD = 0.50
HIGH_SENSITIVITY_THRESHOLD = 0.40

# Model Save Paths
CUSTOM_CNN_MODEL_PATH = MODELS_DIR / "pneumonia_custom_cnn.keras"
TRANSFER_MODEL_PATH = MODELS_DIR / "pneumonia_transfer_densenet.keras"
BEST_MODEL_PATH = MODELS_DIR / "pneumonia_best_model.keras"
