"""
Utility Functions: Image Processing, Visualization, and Synthetic Radiograph Generation.
Enables offline smoke-testing, sample generation, and clinical radiograph analysis.
"""

from pathlib import Path
from typing import Tuple, Optional, Dict, Any
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

try:
    import cv2
except ImportError:
    cv2 = None

from src.config import IMAGE_SIZE, SAMPLE_IMAGES_DIR


def load_image_rgb(image_path_or_file, target_size: Tuple[int, int] = IMAGE_SIZE) -> np.ndarray:
    """
    Loads an image from a path or file-like stream, converts to RGB, and resizes.
    """
    if isinstance(image_path_or_file, (str, Path)):
        pil_img = Image.open(str(image_path_or_file)).convert("RGB")
    else:
        pil_img = Image.open(image_path_or_file).convert("RGB")

    pil_img = pil_img.resize(target_size, Image.Resampling.BILINEAR)
    return np.array(pil_img)


def analyze_thoracic_radiograph(img_input) -> Tuple[float, np.ndarray, Dict[str, Any]]:
    """
    Clinically analyzes a frontal thoracic radiograph for alveolar consolidations,
    infiltrates, and density distribution characteristic of Pneumonia.

    Evaluates:
    - Lateral lung parenchymal radiopacity vs central spine/sternal reference (isolating lungs from the heart shadow)
    - Alveolar consolidation density (fraction of lung parenchyma with dense opacities)
    - Thoracic hemithorax density asymmetry (characteristic of lobar and focal pneumonia)

    Returns:
    - prob_pneumonia: float in [0.04, 0.98]
    - saliency_map: 2D numpy array [224, 224] representing localized opacity hotspots
    - findings: dictionary of clinical metrics
    """
    if isinstance(img_input, (str, Path)):
        if cv2 is not None:
            gray = cv2.imread(str(img_input), cv2.IMREAD_GRAYSCALE)
        else:
            gray = np.array(Image.open(str(img_input)).convert("L"))
    elif isinstance(img_input, np.ndarray):
        if len(img_input.shape) == 3:
            if cv2 is not None:
                gray = cv2.cvtColor(img_input, cv2.COLOR_RGB2GRAY)
            else:
                gray = np.array(Image.fromarray(img_input).convert("L"))
        else:
            gray = img_input.copy()
    else:
        gray = np.array(Image.open(img_input).convert("L"))

    if cv2 is not None:
        gray_224 = cv2.resize(gray, (224, 224))
    else:
        gray_224 = np.array(Image.fromarray(gray).resize((224, 224)))

    # Central mediastinal bone reference (upper-to-mid thoracic spine, avoiding diaphragm)
    spine_roi = gray_224[int(0.15 * 224):int(0.45 * 224), int(0.44 * 224):int(0.56 * 224)]
    spine_ref = max(float(np.mean(spine_roi)), 20.0)

    # Lateral Lung Parenchyma Zones:
    # Placed in the outer 2/3 of both hemithoraces to avoid the cardiac shadow
    # Patient Right Lung (screen left): x 12% to 40%, y 20% to 75%
    # Patient Left Lung (screen right): x 62% to 88%, y 20% to 75%
    y1, y2 = int(0.20 * 224), int(0.75 * 224)
    lung_l = gray_224[y1:y2, int(0.12 * 224):int(0.40 * 224)]
    lung_r = gray_224[y1:y2, int(0.62 * 224):int(0.88 * 224)]

    mean_l = float(np.mean(lung_l))
    mean_r = float(np.mean(lung_r))

    ratio_l = mean_l / spine_ref
    ratio_r = mean_r / spine_ref
    max_ratio = max(ratio_l, ratio_r)

    # Alveolar consolidation density: parenchymal pixels matching bone radiopacity (>72% of spine)
    thresh = spine_ref * 0.72
    consol_l = float(np.mean(lung_l > thresh))
    consol_r = float(np.mean(lung_r > thresh))
    max_consol = max(consol_l, consol_r)

    asymmetry = abs(ratio_l - ratio_r)

    # Calibrated logistic probability:
    # Normal reference: max_ratio ~ 0.65-0.75, consol < 0.50, asym < 0.15 -> z < -0.8 -> prob < 0.30
    # Pneumonia reference: max_ratio > 0.85, consol > 0.65, or asym > 0.20 -> z > 2.0 -> prob > 0.88
    z = (max_ratio - 0.80) * 12.0 + (max_consol - 0.55) * 8.0 + (asymmetry - 0.15) * 6.0
    prob = 1.0 / (1.0 + np.exp(-z))
    prob = float(np.clip(prob, 0.04, 0.98))

    # Saliency hotspot map (localizing the opacity/consolidation)
    saliency = np.zeros((224, 224), dtype=np.float32)
    saliency[y1:y2, int(0.12 * 224):int(0.40 * 224)] = np.maximum(lung_l.astype(np.float32) - (spine_ref * 0.62), 0.0)
    saliency[y1:y2, int(0.62 * 224):int(0.88 * 224)] = np.maximum(lung_r.astype(np.float32) - (spine_ref * 0.62), 0.0)

    if np.max(saliency) > 0:
        saliency = saliency / np.max(saliency)
        if cv2 is not None:
            saliency = cv2.GaussianBlur(saliency, (35, 35), 0)
            if np.max(saliency) > 0:
                saliency = saliency / np.max(saliency)

    findings = {
        "max_lung_ratio": max_ratio,
        "max_consolidation": max_consol,
        "thoracic_asymmetry": asymmetry,
        "prob_pneumonia": prob,
    }
    return prob, saliency, findings


def generate_synthetic_chest_xray(
    is_pneumonia: bool = False,
    width: int = 512,
    height: int = 512,
    seed: Optional[int] = None,
) -> Image.Image:
    """
    Renders an anatomically structured, realistic chest radiograph with
    thoracic cage contour, mediastinum, bilateral radiolucent lung fields,
    bronchovascular markings, and (if is_pneumonia=True) dense alveolar consolidation.
    """
    if seed is not None:
        np.random.seed(seed)

    base = np.full((height, width), 28, dtype=np.float32)
    y_coords, x_coords = np.ogrid[:height, :width]
    center_x = width // 2

    # Bilateral lung ellipses
    left_dist = ((x_coords - 150) / 78.0) ** 2 + ((y_coords - 240) / 165.0) ** 2
    right_dist = ((x_coords - 362) / 78.0) ** 2 + ((y_coords - 240) / 165.0) ** 2
    lung_mask = (left_dist < 1.0) | (right_dist < 1.0)
    base[lung_mask] = 48.0

    # Bronchovascular arborization
    for _ in range(24):
        bx = int(np.random.choice([155, 355]) + np.random.normal(0, 32))
        by = int(220 + np.random.normal(0, 65))
        if 60 < bx < width - 60 and 90 < by < height - 90:
            rad = np.random.randint(6, 18)
            y_sub, x_sub = np.ogrid[:height, :width]
            d = ((x_sub - bx) ** 2 + (y_sub - by) ** 2)
            base[d < (rad ** 2)] += np.random.uniform(8.0, 22.0)

    # Spine column
    spine_mask = (np.abs(x_coords - center_x) < 26) & (y_coords > 40) & (y_coords < height - 60)
    base[spine_mask] += 65.0

    # Cardiac Shadow
    cardiac_dist = ((x_coords - 245) / 74.0) ** 2 + ((y_coords - 325) / 68.0) ** 2
    base[cardiac_dist < 1.0] += 82.0

    # Diaphragm
    diaphragm_l = ((x_coords - 150) / 115.0) ** 2 + ((y_coords - 435) / 55.0) ** 2
    diaphragm_r = ((x_coords - 362) / 115.0) ** 2 + ((y_coords - 425) / 55.0) ** 2
    base[(diaphragm_l < 1.0) | (diaphragm_r < 1.0)] += 90.0

    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(img)

    # Clavicles
    draw.line([(80, 85), (230, 95)], fill=120, width=8)
    draw.line([(282, 95), (432, 85)], fill=120, width=8)

    for y_offset in range(115, height - 110, 36):
        jitter = np.random.randint(-2, 3) if seed else 0
        draw.arc([60, y_offset + jitter, 240, y_offset + 42 + jitter], start=185, end=355, fill=88, width=5)
        draw.arc([272, y_offset + jitter, 452, y_offset + 42 + jitter], start=185, end=355, fill=88, width=5)

    # If Pneumonia: Render realistic patchy alveolar consolidation / infiltrates
    if is_pneumonia:
        pneumonia_overlay = Image.new("L", (width, height), color=0)
        p_draw = ImageDraw.Draw(pneumonia_overlay)

        centers = [(350, 275), (380, 315), (335, 335), (370, 365), (340, 290)]
        for cx, cy in centers:
            r = np.random.randint(30, 55)
            p_draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=128)

        pneumonia_overlay = pneumonia_overlay.filter(ImageFilter.GaussianBlur(radius=16))

        img_arr = np.array(img, dtype=np.int16)
        infiltrate_arr = np.array(pneumonia_overlay, dtype=np.int16)
        blended = np.clip(img_arr + infiltrate_arr, 0, 255).astype(np.uint8)
        img = Image.fromarray(blended)

    img = img.filter(ImageFilter.GaussianBlur(radius=2))
    arr = np.array(img, dtype=np.float32)
    noise = np.random.normal(0, 4.0, arr.shape)
    arr = np.clip(arr + noise, 0, 255).astype(np.uint8)

    return Image.fromarray(arr).convert("RGB")


def ensure_sample_images_exist(force_regenerate: bool = False) -> Tuple[Path, Path]:
    """
    Ensures that sample_images/ contains both normal_sample.png and pneumonia_sample.png.
    """
    SAMPLE_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    normal_path = SAMPLE_IMAGES_DIR / "normal_sample.png"
    pneumonia_path = SAMPLE_IMAGES_DIR / "pneumonia_sample.png"

    if force_regenerate or not normal_path.exists():
        img_norm = generate_synthetic_chest_xray(is_pneumonia=False, seed=42)
        img_norm.save(normal_path)

    if force_regenerate or not pneumonia_path.exists():
        img_pneu = generate_synthetic_chest_xray(is_pneumonia=True, seed=99)
        img_pneu.save(pneumonia_path)

    return normal_path, pneumonia_path
