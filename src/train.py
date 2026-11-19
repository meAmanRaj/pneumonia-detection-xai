"""
End-to-End Model Training Pipeline.
Executes training with EarlyStopping, Learning Rate Annealing, Class Weighting,
and automated clinical evaluation artifact generation.
"""

import argparse
from pathlib import Path
from typing import Optional

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import tensorflow as tf
    from tensorflow import keras
except ImportError:
    plt = None
    tf = None
    keras = None

from src.config import (
    BATCH_SIZE,
    EPOCHS,
    LEARNING_RATE,
    EARLY_STOPPING_PATIENCE,
    REDUCE_LR_PATIENCE,
    REDUCE_LR_FACTOR,
    MODELS_DIR,
    REPORTS_DIR,
    LOGS_DIR,
    CUSTOM_CNN_MODEL_PATH,
    TRANSFER_MODEL_PATH,
)
from src.dataset import load_datasets
from src.models import build_custom_cnn, build_transfer_model
from src.evaluate import evaluate_model_on_dataset


def plot_learning_curves(history: keras.callbacks.History, save_path: Path) -> None:
    """
    Plots training and validation accuracy, loss, and AUC curves over epochs.
    """
    if plt is None:
        return

    hist = history.history
    epochs_range = range(1, len(hist["loss"]) + 1)

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # Loss
    axes[0].plot(epochs_range, hist["loss"], label="Train Loss", color="#1f77b4", lw=2)
    if "val_loss" in hist:
        axes[0].plot(epochs_range, hist["val_loss"], label="Val Loss", color="#ff7f0e", lw=2)
    axes[0].set_title("Binary Cross-Entropy Loss", fontweight="bold")
    axes[0].set_xlabel("Epoch")
    axes[0].set_ylabel("Loss")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    # Accuracy
    axes[1].plot(epochs_range, hist["accuracy"], label="Train Accuracy", color="#2ca02c", lw=2)
    if "val_accuracy" in hist:
        axes[1].plot(epochs_range, hist["val_accuracy"], label="Val Accuracy", color="#d62728", lw=2)
    axes[1].set_title("Classification Accuracy", fontweight="bold")
    axes[1].set_xlabel("Epoch")
    axes[1].set_ylabel("Accuracy")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    # Recall / Sensitivity
    if "recall" in hist:
        axes[2].plot(epochs_range, hist["recall"], label="Train Recall", color="#9467bd", lw=2)
        if "val_recall" in hist:
            axes[2].plot(epochs_range, hist["val_recall"], label="Val Recall", color="#8c564b", lw=2)
        axes[2].set_title("Sensitivity / Recall (Pneumonia)", fontweight="bold")
        axes[2].set_xlabel("Epoch")
        axes[2].set_ylabel("Recall")
        axes[2].legend()
        axes[2].grid(alpha=0.3)

    plt.tight_layout()
    save_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(save_path, dpi=300)
    plt.close(fig)
    print(f"[Training] Learning curves saved to: {save_path}")


def train_pipeline(
    model_type: str = "custom",
    epochs: int = EPOCHS,
    batch_size: int = BATCH_SIZE,
    learning_rate: float = LEARNING_RATE,
    data_dir: Optional[Path] = None,
    output_model_path: Optional[Path] = None,
) -> keras.Model:
    """
    Executes the complete training workflow:
    1. Loads datasets and computes class balancing weights.
    2. Instantiates model architecture.
    3. Trains with callbacks.
    4. Evaluates on unseen test partition.
    5. Saves weights and metrics.
    """
    if tf is None:
        raise ImportError("TensorFlow is required for training. Please install tensorflow.")

    print(f"\n[Training] Starting Pneumonia Detection Pipeline (Model: {model_type.upper()})")
    print(f"[Training] Epochs: {epochs} | Batch Size: {batch_size} | Learning Rate: {learning_rate}")

    train_ds, val_ds, test_ds, class_weights = load_datasets(
        data_dir=data_dir,
        batch_size=batch_size,
    )

    print(f"[Training] Computed Class Weights: Normal (0): {class_weights[0]:.2f}, Pneumonia (1): {class_weights[1]:.2f}")

    # Build model
    if model_type.lower() == "custom":
        model = build_custom_cnn(learning_rate=learning_rate)
        default_save = CUSTOM_CNN_MODEL_PATH
    elif model_type.lower() in ["transfer", "densenet", "densenet121"]:
        model = build_transfer_model(base_architecture="DenseNet121", learning_rate=learning_rate)
        default_save = TRANSFER_MODEL_PATH
    elif model_type.lower() in ["mobilenet", "mobilenetv2"]:
        model = build_transfer_model(base_architecture="MobileNetV2", learning_rate=learning_rate)
        default_save = MODELS_DIR / "pneumonia_mobilenet.keras"
    else:
        raise ValueError(f"Unknown model_type '{model_type}'. Choose 'custom', 'transfer', or 'mobilenet'.")

    save_path = output_model_path or default_save
    save_path.parent.mkdir(parents=True, exist_ok=True)

    # Callbacks
    callbacks = [
        keras.callbacks.EarlyStopping(
            monitor="val_recall",
            mode="max",
            patience=EARLY_STOPPING_PATIENCE,
            restore_best_weights=True,
            verbose=1,
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor="val_loss",
            factor=REDUCE_LR_FACTOR,
            patience=REDUCE_LR_PATIENCE,
            min_lr=1e-7,
            verbose=1,
        ),
        keras.callbacks.ModelCheckpoint(
            filepath=str(save_path),
            monitor="val_recall",
            mode="max",
            save_best_only=True,
            verbose=1,
        ),
    ]

    # Optional TensorBoard logging if tensorboard is installed
    try:
        import tensorboard
        callbacks.append(keras.callbacks.TensorBoard(log_dir=str(LOGS_DIR / model_type)))
    except ImportError:
        pass

    # Train
    history = model.fit(
        train_ds,
        validation_data=val_ds,
        epochs=epochs,
        class_weight=class_weights,
        callbacks=callbacks,
        verbose=1,
    )

    # Save learning curves
    learning_curve_path = REPORTS_DIR / f"{model_type}_learning_curves.png"
    plot_learning_curves(history, learning_curve_path)

    # Save final model if checkpoint didn't trigger
    model.save(save_path)
    print(f"[Training] Model successfully saved to: {save_path}")

    # Final clinical evaluation on test set
    print("\n[Evaluation] Running validation against holdout test partition...")
    evaluate_model_on_dataset(model, test_ds, save_reports=True)

    return model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train Pneumonia Detection Deep Learning Model")
    parser.add_argument("--model_type", type=str, default="custom", choices=["custom", "transfer", "mobilenet"],
                        help="Neural network architecture to train.")
    parser.add_argument("--epochs", type=int, default=EPOCHS, help="Number of training epochs.")
    parser.add_argument("--batch_size", type=int, default=BATCH_SIZE, help="Training batch size.")
    parser.add_argument("--lr", type=float, default=LEARNING_RATE, help="Initial learning rate.")
    parser.add_argument("--data_dir", type=str, default=None, help="Path to chest_xray root directory.")
    parser.add_argument("--output", type=str, default=None, help="Custom path to save model (.keras).")

    args = parser.parse_args()
    data_path = Path(args.data_dir) if args.data_dir else None
    out_path = Path(args.output) if args.output else None

    train_pipeline(
        model_type=args.model_type,
        epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.lr,
        data_dir=data_path,
        output_model_path=out_path,
    )
