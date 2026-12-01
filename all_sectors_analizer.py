import csv
from pathlib import Path

import numpy as np


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def analyze_all_sectors() -> None:
    analysis_file = RESULTS_DIR / "sensors_analysis.csv"
    output_file = RESULTS_DIR / "all_sectors.csv"

    data = np.genfromtxt(analysis_file, delimiter=",", names=True)
    indices = data["sector_index"].astype(int)
    means = data["mean_temperature"]

    valid = np.isfinite(means)
    valid_indices = indices[valid]
    valid_means = means[valid]

    cold_order = np.argsort(valid_means)
    hot_order = np.argsort(valid_means)[::-1]
    average = np.mean(valid_means)
    close_order = np.argsort(np.abs(valid_means - average))

    categories = {}
    for position in cold_order[:10]:
        categories[int(valid_indices[position])] = "coldest"

    for position in hot_order[:10]:
        categories[int(valid_indices[position])] = "warmest"

    for position in close_order[:30]:
        sector_index = int(valid_indices[position])
        if sector_index not in categories:
            categories[sector_index] = "near_average"

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["sector_index", "category"])
        for sector_index in sorted(categories):
            writer.writerow([sector_index, categories[sector_index]])


if __name__ == "__main__":
    analyze_all_sectors()
