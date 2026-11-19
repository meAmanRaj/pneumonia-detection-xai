# Pneumonia Detection from Chest X-Ray Images Using Deep Learning & Explainable AI (Grad-CAM)

![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15%2B-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

An end-to-end, clinically oriented Deep Learning system designed to detect **Pneumonia** from Chest X-Ray (CXR) radiographs and provide visual explanations of its predictions using **Grad-CAM (Gradient-weighted Class Activation Mapping)**.

---

## 👥 Project Team
* **Aman Raj** (E23CSEU0928)
* **Raaghav Sharma** (E23CSEU0914)
* **Aman Kumar** (E23CSEU2444)

---

## 📌 Table of Contents
1. [Project Overview](#-project-overview)
2. [Clinical Problem & Deep Learning Rationale](#-clinical-problem--deep-learning-rationale)
3. [Key Features](#-key-features)
4. [System Architecture](#-system-architecture)
5. [Dataset Structure](#-dataset-structure)
6. [Explainable AI (Grad-CAM) Methodology](#-explainable-ai-grad-cam-methodology)
7. [Installation & Local Setup](#-installation--local-setup)
8. [Running the Streamlit Web Application](#-running-the-streamlit-web-application)
9. [Training the Model (Local & Google Colab)](#-training-the-model-local--google-colab)
10. [Model Evaluation & Clinical Metrics](#-model-evaluation--clinical-metrics)
11. [Project Directory Layout](#-project-directory-layout)
12. [Ethical Considerations & Disclaimer](#-ethical-considerations--disclaimer)

---

## 🩺 Project Overview
Pneumonia is an inflammatory lung condition primarily affecting the microscopic air sacs known as alveoli. Prompt identification is critical to preventing severe respiratory distress and mortality, especially in pediatric and elderly populations. While chest radiographs are the primary diagnostic modality, visual analysis is time-intensive and susceptible to inter-observer variability.

This project implements an AI-assisted diagnostic pipeline:
* **Custom CNN & Transfer Learning (DenseNet121 / MobileNetV2)** models trained to classify frontal chest X-rays as **Normal** or **Pneumonia**.
* **Imbalanced Dataset Handling** using class weights and customized loss functions to prioritize **High Sensitivity (Recall)**.
* **Explainable AI (XAI)** using **Grad-CAM** to produce localized heatmaps, highlighting lung consolidation and infiltrate areas so healthcare professionals can verify model decisions.
* **Interactive Streamlit Web Dashboard** providing immediate inference, probability scores, and heatmap visualizations.

---

## 🔬 System Architecture

```mermaid
flowchart LR
    A[Chest X-Ray Image] --> B[Data Preprocessing & Augmentation]
    B --> C[Deep Learning Classifier]
    C -->|Feature Maps & Gradients| D[Grad-CAM XAI Engine]
    C -->|Binary Logits / Probability| E[Prediction: Normal vs Pneumonia]
    D --> F[Class Activation Heatmap]
    A --> G[Overlay Generator]
    F --> G
    G --> H[Streamlit UI: Diagnostic Report]
    E --> H
```

---

## 🚀 Key Features

* **Dual Architecture Approach:**
  * **Custom 4-block CNN:** Built from scratch with Conv2D, BatchNormalization, Dropout, and GlobalAveragePooling.
  * **Transfer Learning:** Pre-trained **DenseNet121 / MobileNetV2** with ImageNet weights, fine-tuned for high-sensitivity medical screening.
* **Explainable AI (Grad-CAM):**
  * Solves the deep learning "black box" problem by backpropagating category gradients into the final convolutional feature maps.
  * Overlays thermal activation maps directly onto thoracic opacities.
* **Clinical Metric Suite:**
  * Calculates Accuracy, Sensitivity (Recall), Specificity, Precision, F1-Score, and Area Under ROC Curve (AUC).
* **Interactive Streamlit Web App:**
  * Drag-and-drop or use included sample X-rays.
  * Adjustable threshold slider to balance sensitivity vs specificity.
  * Dynamic visual toggle between raw image, heatmap, and overlaid blend.

---

## 📁 Dataset Structure
We utilize the benchmark **Chest X-Ray Images (Pneumonia)** dataset (Kermany et al., Cell 2018):
* Total images: 5,856 pediatric chest X-ray images (anterior-posterior).
* Two categories: `NORMAL` and `PNEUMONIA` (Bacterial & Viral).

Organized as follows:
```text
data/chest_xray/
├── train/
│   ├── NORMAL/
│   └── PNEUMONIA/
├── val/
│   ├── NORMAL/
│   └── PNEUMONIA/
└── test/
    ├── NORMAL/
    └── PNEUMONIA/
```

---

## 💡 Explainable AI (Grad-CAM) Methodology
Grad-CAM computes the importance of each feature map in the last convolutional layer for a target category $c$:

$$\alpha_k^c = \frac{1}{Z} \sum_{i=1}^U \sum_{j=1}^V \frac{\partial y^c}{\partial A_{i,j}^k}$$

Where:
* $y^c$ is the model score for class $c$ (e.g. Pneumonia).
* $A^k$ is the $k$-th feature map of the convolutional layer.
* $Z$ is the spatial area ($U \times V$) of the feature map.

The final localized heatmap is obtained via a weighted linear combination passed through a ReLU activation:

$$L_{\text{Grad-CAM}}^c = \text{ReLU}\left(\sum_k \alpha_k^c A^k\right)$$

The ReLU ensures that the heatmap only highlights features that contribute *positively* to detecting the target condition.

---

## 💻 Installation & Local Setup

### 1. Prerequisites
* Python 3.10, 3.11, or 3.12
* Git

### 2. Clone or Navigate to the Workspace
```bash
cd /Users/amanraj/.gemini/antigravity/scratch/pneumonia-detection-xai
```

### 3. Create and Activate Virtual Environment
```bash
python3.12 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🌐 Running the Streamlit Web Application

Run the application with one command:
```bash
streamlit run app.py
```
Then open `http://localhost:8501` in your browser.

You can immediately test the application using:
1. The **Sample Normal X-Ray** button.
2. The **Sample Pneumonia X-Ray** button.
3. Or by uploading any custom chest X-ray image (`.jpg`, `.jpeg`, `.png`).

---

## 🏋️ Training the Model (Local & Google Colab)

### Option 1: On Google Colab (Recommended for Free GPU)
1. Open [Google Colab](https://colab.research.google.com).
2. Upload the notebook located at `notebooks/pneumonia_detection_colab.ipynb`.
3. Select **Runtime -> Change runtime type -> T4 GPU**.
4. Run all cells sequentially. The notebook will automatically download the dataset, train both models, generate evaluation matrices, and export the trained model.

### Option 2: Train Locally via Python CLI
```bash
# Generate synthetic dataset for smoke-testing
python scripts/generate_sample_data.py

# Train Custom CNN
python -m src.train --model_type custom --epochs 15 --batch_size 32

# Train Transfer Learning (DenseNet121)
python -m src.train --model_type transfer --epochs 15 --batch_size 32
```

---

## 📊 Evaluation & Clinical Metrics
In clinical diagnosis, **False Negatives (missing a diseased patient)** are far more dangerous than False Positives. Therefore, the pipeline prioritizes **Recall (Sensitivity)**:

| Metric | Target / Benchmark |
| :--- | :--- |
| **Accuracy** | ~92% - 94% |
| **Sensitivity (Recall)** | > 95% |
| **Specificity** | ~88% - 92% |
| **ROC-AUC** | > 0.96 |

Evaluation curves and confusion matrices are automatically saved to `reports/`.

---

## 📂 Project Directory Layout
```text
pneumonia-detection-xai/
├── README.md                           <- Comprehensive project documentation
├── requirements.txt                    <- Python package requirements
├── app.py                              <- Interactive Streamlit diagnostic web app
├── notebooks/
│   └── pneumonia_detection_colab.ipynb <- Complete Google Colab GPU notebook
├── src/
│   ├── __init__.py                     <- Module initialization
│   ├── config.py                       <- Hyperparameters, paths & global config
│   ├── dataset.py                      <- Dataset loaders, augmentations & weights
│   ├── models.py                       <- Custom CNN & Transfer Learning architectures
│   ├── gradcam.py                      <- Grad-CAM mathematical implementation & heatmaps
│   ├── evaluate.py                     <- Confusion matrix, ROC & metric reporting
│   ├── train.py                        <- End-to-end model training script
│   └── utils.py                        <- Image loaders & visualization utilities
├── sample_images/                      <- Pre-bundled normal and pneumonia X-ray samples
│   ├── normal_sample.png
│   └── pneumonia_sample.png
├── models/                             <- Directory where trained .keras models are stored
├── reports/                            <- Generated evaluation figures & confusion matrices
└── scripts/
    ├── generate_sample_data.py         <- Generates mock dataset for instant local testing
    └── download_dataset.sh             <- Dataset download helper script
```

---

## ⚠️ Ethical Considerations & Clinical Disclaimer
This system is developed strictly as an **educational and assistive research tool** in accordance with medical AI safety guidelines. It is not intended as a replacement for certified radiologist interpretation or standalone clinical diagnosis.
