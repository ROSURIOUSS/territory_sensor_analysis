import csv
from pathlib import Path

import numpy as np


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def analyze_problems(all_sectors: np.ndarray) -> None:
    RESULTS_DIR.mkdir(exist_ok=True)
    output_file = RESULTS_DIR / "sensors_problems.csv"

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "sector_index",
            "nan_count",
            "too_low_count",
            "too_high_count",
            "invalid_count"
        ])

        for sector_index, sector in enumerate(all_sectors.reshape(-1, 10, 10)):
            median = np.nanmedian(sector)
            nan_count = int(np.isnan(sector).sum())
            too_low_count = int(np.sum(sector < median - 10))
            too_high_count = int(np.sum(sector > median + 10))
            invalid_count = nan_count + too_low_count + too_high_count

            writer.writerow([
                sector_index,
                nan_count,
                too_low_count,
                too_high_count,
                invalid_count
            ])
