from pathlib import Path

import numpy as np


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data_files" / "sensors.csv"


def load_data() -> np.ndarray:
    return np.genfromtxt(DATA_FILE, delimiter=",", dtype=np.float64)


def create_sector_view(data: np.ndarray) -> np.ndarray:
    if data.shape != (120, 140):
        raise ValueError(f"Expected matrix shape (120, 140), got {data.shape}")
    return data.reshape(12, 10, 14, 10).transpose(0, 2, 1, 3)
