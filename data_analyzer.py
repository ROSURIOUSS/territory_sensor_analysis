import csv
from pathlib import Path

import numpy as np


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def analyze_sector(sector: np.ndarray, sector_number: int) -> dict:
    return {
        "sector_index": sector_number,
        "min_temperature": float(np.nanmin(sector)),
        "max_temperature": float(np.nanmax(sector)),
        "mean_temperature": float(np.nanmean(sector)),
        "median_temperature": float(np.nanmedian(sector)),
        "temperature_range": float(np.nanmax(sector) - np.nanmin(sector))
    }


def process_data_sectors(all_sectors: np.ndarray) -> None:
    RESULTS_DIR.mkdir(exist_ok=True)
    output_file = RESULTS_DIR / "sensors_analysis.csv"
    fields = [
        "sector_index",
        "min_temperature",
        "max_temperature",
        "mean_temperature",
        "median_temperature",
        "temperature_range"
    ]

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()

        for sector_index, sector in enumerate(all_sectors.reshape(-1, 10, 10)):
            writer.writerow(analyze_sector(sector, sector_index))
