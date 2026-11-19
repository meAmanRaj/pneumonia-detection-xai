"""
Evaluation and Clinical Validation Module.
Computes Confusion Matrix, Precision, Recall, F1, Specificity, and ROC-AUC curves.
"""

import json
from pathlib import Path
from typing import Dict, Any, Optional
import numpy as np

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import seaborn as sns
    from sklearn.metrics import (
        confusion_matrix,
        classification_report,
        roc_curve,
        auc,
        precision_recall_curve,
        accuracy_score,
        precision_score,
        recall_score,
        f1_score,
    )
except ImportError:
    plt = None
    sns = None

try:
    import tensorflow as tf
    from tensorflow import keras
except ImportError:
    tf = None
    keras = None

from src.config import REPORTS_DIR, CLASS_NAMES, DEFAULT_THRESHOLD


def compute_clinical_metrics(
    y_true: np.ndarray,
    y_pred_probs: np.ndarray,
    threshold: float = DEFAULT_THRESHOLD,
) -> Dict[str, Any]:
    """
    Computes comprehensive binary classification metrics for clinical reporting.
    """
    y_pred_binary = (y_pred_probs >= threshold).astype(int)

    acc = float(accuracy_score(y_true, y_pred_binary))
    prec = float(precision_score(y_true, y_pred_binary, zero_division=0))
    rec = float(recall_score(y_true, y_pred_binary, zero_division=0))
    f1 = float(f1_score(y_true, y_pred_binary, zero_division=0))

    cm = confusion_matrix(y_true, y_pred_binary)
    tn, fp, fn, tp = cm.ravel()

    # Clinical Specificity: TN / (TN + FP)
    specificity = float(tn / (tn + fp)) if (tn + fp) > 0 else 0.0

    # ROC AUC
    fpr, tpr, _ = roc_curve(y_true, y_pred_probs)
    roc_auc = float(auc(fpr, tpr))

    metrics = {
        "threshold": threshold,
        "accuracy": acc,
        "precision": prec,
        "recall_sensitivity": rec,
        "specificity": specificity,
        "f1_score": f1,
        "roc_auc": roc_auc,
        "true_positives": int(tp),
        "false_positives": int(fp),
        "true_negatives": int(tn),
        "false_negatives": int(fn),
        "confusion_matrix": cm.tolist(),
    }
    return metrics


def plot_and_save_confusion_matrix(
    cm: np.ndarray,
    output_path: Optional[Path] = None,
    title: str = "Confusion Matrix - Pneumonia Detection",
) -> None:
    """
    Plots a high-resolution styled confusion matrix heatmap.
    """
    if plt is None or sns is None:
        return

    save_path = output_path or (REPORTS_DIR / "confusion_matrix.png")
    save_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=CLASS_NAMES,
        yticklabels=CLASS_NAMES,
        cbar=True,
        ax=ax,
    )
    ax.set_title(title, fontsize=12, fontweight="bold", pad=12)
    ax.set_xlabel("Predicted Diagnosis", fontsize=10, fontweight="bold")
    ax.set_ylabel("True Diagnosis (Ground Truth)", fontsize=10, fontweight="bold")
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close(fig)
    print(f"[Evaluation] Saved Confusion Matrix plot to: {save_path}")


def plot_and_save_roc_curve(
    y_true: np.ndarray,
    y_pred_probs: np.ndarray,
    output_path: Optional[Path] = None,
    title: str = "Receiver Operating Characteristic (ROC)",
) -> None:
    """
    Plots and saves the ROC curve with AUC score.
    """
    if plt is None:
        return

    save_path = output_path or (REPORTS_DIR / "roc_curve.png")
    save_path.parent.mkdir(parents=True, exist_ok=True)

    fpr, tpr, _ = roc_curve(y_true, y_pred_probs)
    roc_auc = auc(fpr, tpr)

    fig, ax = plt.subplots(figsize=(6, 5))
    ax.plot(fpr, tpr, color="#007acc", lw=2.5, label=f"Model ROC (AUC = {roc_auc:.3f})")
    ax.plot([0, 1], [0, 1], color="grey", lw=1.5, linestyle="--", label="Random Classifier")
    ax.set_xlim([0.0, 1.0])
    ax.set_ylim([0.0, 1.05])
    ax.set_xlabel("False Positive Rate (1 - Specificity)", fontsize=10, fontweight="bold")
    ax.set_ylabel("True Positive Rate (Sensitivity)", fontsize=10, fontweight="bold")
    ax.set_title(title, fontsize=12, fontweight="bold", pad=12)
    ax.legend(loc="lower right")
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300)
    plt.close(fig)
    print(f"[Evaluation] Saved ROC Curve plot to: {save_path}")


def evaluate_model_on_dataset(
    model: keras.Model,
    dataset: tf.data.Dataset,
    threshold: float = DEFAULT_THRESHOLD,
    save_reports: bool = True,
) -> Dict[str, Any]:
    """
    Evaluates model across entire dataset, computes metrics, and generates clinical report artifacts.
    """
    y_true_list = []
    y_pred_list = []

    print("[Evaluation] Computing predictions on test dataset...")
    for images, labels in dataset:
        preds = model.predict(images, verbose=0)
        y_pred_list.extend(preds.flatten().tolist())
        y_true_list.extend(labels.numpy().flatten().tolist())

    y_true = np.array(y_true_list)
    y_pred = np.array(y_pred_list)

    metrics = compute_clinical_metrics(y_true, y_pred, threshold=threshold)

    print("\n" + "=" * 50)
    print("CLINICAL EVALUATION REPORT")
    print("=" * 50)
    print(f"Accuracy:            {metrics['accuracy'] * 100:.2f}%")
    print(f"Sensitivity (Recall): {metrics['recall_sensitivity'] * 100:.2f}% (Critical for Pneumonia detection)")
    print(f"Specificity:         {metrics['specificity'] * 100:.2f}%")
    print(f"Precision:           {metrics['precision'] * 100:.2f}%")
    print(f"F1-Score:            {metrics['f1_score']:.4f}")
    print(f"ROC-AUC:             {metrics['roc_auc']:.4f}")
    print(f"False Negatives:     {metrics['false_negatives']} (Missed pneumonia cases)")
    print(f"False Positives:     {metrics['false_positives']} (Healthy flagged)")
    print("=" * 50)

    if save_reports:
        cm_array = np.array(metrics["confusion_matrix"])
        plot_and_save_confusion_matrix(cm_array)
        plot_and_save_roc_curve(y_true, y_pred)

        metrics_file = REPORTS_DIR / "evaluation_metrics.json"
        with open(metrics_file, "w") as f:
            json.dump(metrics, f, indent=4)
        print(f"[Evaluation] Metrics saved to {metrics_file}")

    return metrics
