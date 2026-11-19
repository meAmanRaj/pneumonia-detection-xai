"""
Data Loading, Preprocessing, and Augmentation Pipeline.
Handles class imbalance, tf.data performance optimization, and data augmentation.
"""

import os
from pathlib import Path
from typing import Dict, Tuple, Optional
import numpy as np

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
except ImportError:
    tf = None
    keras = None
    layers = None

from src.config import (
    IMAGE_SIZE,
    BATCH_SIZE,
    RANDOM_SEED,
    TRAIN_DIR,
    VAL_DIR,
    TEST_DIR,
)


def build_augmentation_layer() -> keras.Sequential:
    """
    Builds a data augmentation sequential block for chest radiographs.
    Applies small translations, mild rotations, and horizontal flips.
    Note: Vertical flip is omitted because anatomical orientation is standardized.
    """
    return keras.Sequential(
        [
            layers.RandomFlip("horizontal", seed=RANDOM_SEED),
            layers.RandomRotation(factor=0.05, fill_mode="constant", seed=RANDOM_SEED),
            layers.RandomZoom(height_factor=(-0.05, 0.05), width_factor=(-0.05, 0.05), seed=RANDOM_SEED),
            layers.RandomContrast(factor=0.1, seed=RANDOM_SEED),
        ],
        name="radiograph_augmentation",
    )


def count_samples_per_class(directory: Path) -> Dict[str, int]:
    """
    Counts the number of samples in each class subdirectory.
    """
    counts = {}
    if not directory.exists():
        return counts

    for class_folder in directory.iterdir():
        if class_folder.is_dir() and not class_folder.name.startswith("."):
            valid_extensions = {".jpg", ".jpeg", ".png", ".bmp"}
            images = [
                f for f in class_folder.iterdir()
                if f.suffix.lower() in valid_extensions and not f.name.startswith(".")
            ]
            counts[class_folder.name] = len(images)
    return counts


def calculate_class_weights(train_counts: Dict[str, int]) -> Dict[int, float]:
    """
    Calculates balanced class weights to compensate for class imbalance:
        weight_class_i = total_samples / (num_classes * count_class_i)
    """
    total = sum(train_counts.values())
    num_classes = len(train_counts)
    if total == 0 or num_classes == 0:
        return {0: 1.0, 1: 1.0}

    # NORMAL is class 0, PNEUMONIA is class 1
    normal_count = train_counts.get("NORMAL", 1)
    pneumonia_count = train_counts.get("PNEUMONIA", 1)

    weight_0 = float(total / (num_classes * max(normal_count, 1)))
    weight_1 = float(total / (num_classes * max(pneumonia_count, 1)))

    return {0: weight_0, 1: weight_1}


def load_datasets(
    data_dir: Optional[Path] = None,
    image_size: Tuple[int, int] = IMAGE_SIZE,
    batch_size: int = BATCH_SIZE,
    val_split_from_train: bool = True,
    val_ratio: float = 0.15,
) -> Tuple[tf.data.Dataset, tf.data.Dataset, tf.data.Dataset, Dict[int, float]]:
    """
    Loads training, validation, and test datasets.
    Handles Kaggle chest X-ray caveat where 'val' directory contains only 16 images.
    If 'val' directory has < 50 images and val_split_from_train is True,
    it automatically partitions a representative 15% validation split from 'train'.
    """
    if tf is None:
        raise ImportError("TensorFlow is required to load datasets. Please install tensorflow.")

    base_dir = data_dir or TRAIN_DIR.parent
    train_path = base_dir / "train"
    val_path = base_dir / "val"
    test_path = base_dir / "test"

    train_counts = count_samples_per_class(train_path)
    val_counts = count_samples_per_class(val_path)
    total_val_samples = sum(val_counts.values())

    # Check whether we should partition a validation set from train
    should_split_train = val_split_from_train and (total_val_samples < 50)

    if should_split_train:
        print(f"[Dataset] Kaggle 'val' folder has only {total_val_samples} images. "
              f"Creating an automated {int(val_ratio * 100)}% stratified validation split from train directory.")
        train_ds = tf.keras.utils.image_dataset_from_directory(
            train_path,
            validation_split=val_ratio,
            subset="training",
            seed=RANDOM_SEED,
            image_size=image_size,
            batch_size=batch_size,
            label_mode="binary",
            shuffle=True,
        )
        val_ds = tf.keras.utils.image_dataset_from_directory(
            train_path,
            validation_split=val_ratio,
            subset="validation",
            seed=RANDOM_SEED,
            image_size=image_size,
            batch_size=batch_size,
            label_mode="binary",
            shuffle=False,
        )
    else:
        train_ds = tf.keras.utils.image_dataset_from_directory(
            train_path,
            image_size=image_size,
            batch_size=batch_size,
            label_mode="binary",
            shuffle=True,
        )
        val_ds = tf.keras.utils.image_dataset_from_directory(
            val_path,
            image_size=image_size,
            batch_size=batch_size,
            label_mode="binary",
            shuffle=False,
        )

    test_ds = tf.keras.utils.image_dataset_from_directory(
        test_path,
        image_size=image_size,
        batch_size=batch_size,
        label_mode="binary",
        shuffle=False,
    )

    class_weights = calculate_class_weights(train_counts)

    # Performance optimization: cache and prefetch
    autotune = tf.data.AUTOTUNE
    train_ds = train_ds.cache().prefetch(buffer_size=autotune)
    val_ds = val_ds.cache().prefetch(buffer_size=autotune)
    test_ds = test_ds.cache().prefetch(buffer_size=autotune)

    return train_ds, val_ds, test_ds, class_weights
