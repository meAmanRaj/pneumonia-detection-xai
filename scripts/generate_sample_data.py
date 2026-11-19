"""
Sample Data & Mock Dataset Generator.
Generates realistic synthetic radiographs to test the training and inference pipeline offline.
"""

import sys
from pathlib import Path

# Add project root to sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.utils import generate_synthetic_chest_xray, ensure_sample_images_exist
from src.config import DATA_DIR


def generate_mock_dataset(num_train: int = 16, num_val: int = 6, num_test: int = 6):
    """
    Creates a tiny synthetic dataset under data/chest_xray/ for local smoke tests.
    """
    print("[DataGen] Generating sample test images...")
    ensure_sample_images_exist()

    splits = {
        "train": num_train,
        "val": num_val,
        "test": num_test,
    }

    for split_name, count in splits.items():
        normal_dir = DATA_DIR / split_name / "NORMAL"
        pneumonia_dir = DATA_DIR / split_name / "PNEUMONIA"
        normal_dir.mkdir(parents=True, exist_ok=True)
        pneumonia_dir.mkdir(parents=True, exist_ok=True)

        for i in range(count):
            n_img = generate_synthetic_chest_xray(is_pneumonia=False, seed=100 + i)
            n_img.save(normal_dir / f"mock_normal_{i}.png")

            p_img = generate_synthetic_chest_xray(is_pneumonia=True, seed=200 + i)
            p_img.save(pneumonia_dir / f"mock_pneumonia_{i}.png")

    print(f"[DataGen] Mock dataset successfully created at: {DATA_DIR}")


if __name__ == "__main__":
    generate_mock_dataset()
