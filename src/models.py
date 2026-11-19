"""
Deep Learning Model Architectures:
1. Custom Deep Convolutional Neural Network (CNN)
2. Transfer Learning via Pre-trained Feature Extractors (DenseNet121 / MobileNetV2)
"""

from typing import Tuple, Optional

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers, models
    from tensorflow.keras.applications import DenseNet121, MobileNetV2, ResNet50V2
except ImportError:
    tf = None
    keras = None
    layers = None
    models = None
    DenseNet121 = None
    MobileNetV2 = None
    ResNet50V2 = None

from src.config import INPUT_SHAPE, LEARNING_RATE
from src.dataset import build_augmentation_layer


def get_standard_metrics():
    """
    Returns standard medical diagnostic metrics for binary classification:
    Accuracy, Precision, Recall (Sensitivity), and AUC (Area Under ROC Curve).
    """
    return [
        keras.metrics.BinaryAccuracy(name="accuracy"),
        keras.metrics.Precision(name="precision"),
        keras.metrics.Recall(name="recall"),
        keras.metrics.AUC(name="auc"),
    ]


def build_custom_cnn(
    input_shape: Tuple[int, int, int] = INPUT_SHAPE,
    dropout_rate: float = 0.35,
    learning_rate: float = LEARNING_RATE,
    include_augmentation: bool = True,
) -> keras.Model:
    """
    Builds a 4-stage convolutional neural network specifically engineered
    for grayscale/RGB thoracic radiograph feature extraction.

    Architecture highlights:
    - Progressive receptive fields: 32 -> 64 -> 128 -> 256 filters
    - Batch Normalization after convolutions for gradient stability
    - Global Average Pooling to mitigate spatial overfitting
    - Dropout regularizers to prevent memorization
    """
    if tf is None:
        raise ImportError("TensorFlow required. Please install tensorflow.")

    inputs = keras.Input(shape=input_shape, name="radiograph_input")
    x = inputs

    if include_augmentation:
        augmentation = build_augmentation_layer()
        x = augmentation(x)

    # Normalize pixel intensities from [0, 255] to [0.0, 1.0]
    x = layers.Rescaling(1.0 / 255.0, name="rescaling")(x)

    # --- Block 1 ---
    x = layers.Conv2D(32, (3, 3), padding="same", activation="relu", name="conv1_1")(x)
    x = layers.BatchNormalization(name="bn1_1")(x)
    x = layers.Conv2D(32, (3, 3), padding="same", activation="relu", name="conv1_2")(x)
    x = layers.BatchNormalization(name="bn1_2")(x)
    x = layers.MaxPooling2D(pool_size=(2, 2), name="pool1")(x)

    # --- Block 2 ---
    x = layers.Conv2D(64, (3, 3), padding="same", activation="relu", name="conv2_1")(x)
    x = layers.BatchNormalization(name="bn2_1")(x)
    x = layers.Conv2D(64, (3, 3), padding="same", activation="relu", name="conv2_2")(x)
    x = layers.BatchNormalization(name="bn2_2")(x)
    x = layers.MaxPooling2D(pool_size=(2, 2), name="pool2")(x)

    # --- Block 3 ---
    x = layers.Conv2D(128, (3, 3), padding="same", activation="relu", name="conv3_1")(x)
    x = layers.BatchNormalization(name="bn3_1")(x)
    x = layers.Conv2D(128, (3, 3), padding="same", activation="relu", name="conv3_2")(x)
    x = layers.BatchNormalization(name="bn3_2")(x)
    x = layers.MaxPooling2D(pool_size=(2, 2), name="pool3")(x)

    # --- Block 4 (Target layer for Grad-CAM) ---
    x = layers.Conv2D(256, (3, 3), padding="same", activation="relu", name="last_conv_layer")(x)
    x = layers.BatchNormalization(name="bn4_1")(x)
    x = layers.MaxPooling2D(pool_size=(2, 2), name="pool4")(x)

    # --- Classification Head ---
    x = layers.GlobalAveragePooling2D(name="global_avg_pool")(x)
    x = layers.Dense(256, activation="relu", name="dense_features")(x)
    x = layers.BatchNormalization(name="bn_dense")(x)
    x = layers.Dropout(dropout_rate, name="dropout_1")(x)
    x = layers.Dense(64, activation="relu", name="dense_compact")(x)
    x = layers.Dropout(dropout_rate / 2.0, name="dropout_2")(x)

    # Binary classification output: 0.0 -> Normal, 1.0 -> Pneumonia
    outputs = layers.Dense(1, activation="sigmoid", name="pneumonia_output")(x)

    model = keras.Model(inputs=inputs, outputs=outputs, name="Pneumonia_Custom_CNN")
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=learning_rate),
        loss="binary_crossentropy",
        metrics=get_standard_metrics(),
    )
    return model


def build_transfer_model(
    base_architecture: str = "DenseNet121",
    input_shape: Tuple[int, int, int] = INPUT_SHAPE,
    fine_tune_layers: int = 30,
    learning_rate: float = LEARNING_RATE,
    dropout_rate: float = 0.4,
) -> keras.Model:
    """
    Builds a Transfer Learning model using pre-trained ImageNet backbones.
    DenseNet121 is the gold standard used in Stanford's CheXNet paper.
    """
    if tf is None:
        raise ImportError("TensorFlow required. Please install tensorflow.")

    inputs = keras.Input(shape=input_shape, name="radiograph_input")
    x = layers.Rescaling(1.0 / 255.0, name="rescaling")(inputs)

    # Select backbone
    arch_lower = base_architecture.lower()
    if "densenet" in arch_lower:
        base_model = DenseNet121(weights="imagenet", include_top=False, input_tensor=x)
    elif "mobilenet" in arch_lower:
        base_model = MobileNetV2(weights="imagenet", include_top=False, input_tensor=x)
    elif "resnet" in arch_lower:
        base_model = ResNet50V2(weights="imagenet", include_top=False, input_tensor=x)
    else:
        raise ValueError(f"Unsupported architecture: {base_architecture}. Use DenseNet121, MobileNetV2, or ResNet50V2.")

    # Freeze base model weights, then selectively unfreeze the top N layers for fine-tuning
    base_model.trainable = True
    if fine_tune_layers > 0:
        for layer in base_model.layers[:-fine_tune_layers]:
            layer.trainable = False
    else:
        base_model.trainable = False

    x = base_model.output
    x = layers.GlobalAveragePooling2D(name="transfer_avg_pool")(x)
    x = layers.Dense(256, activation="relu", name="transfer_dense_1")(x)
    x = layers.BatchNormalization(name="transfer_bn")(x)
    x = layers.Dropout(dropout_rate, name="transfer_dropout")(x)
    outputs = layers.Dense(1, activation="sigmoid", name="pneumonia_output")(x)

    model = keras.Model(inputs=inputs, outputs=outputs, name=f"Pneumonia_{base_architecture}")
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=learning_rate),
        loss="binary_crossentropy",
        metrics=get_standard_metrics(),
    )
    return model
