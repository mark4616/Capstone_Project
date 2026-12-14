import os

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import requests

API_URL = "http://127.0.0.1:8000/countries"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "exported_countries.csv")
PLOT_PATH = os.path.join(BASE_DIR, "population_vs_area.png")


def fetch_countries() -> pd.DataFrame:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return pd.DataFrame(response.json())


def plot_population_vs_area(df: pd.DataFrame, path: str = PLOT_PATH) -> None:
    fig, ax = plt.subplots(figsize=(10, 7))
    ax.scatter(df["population"], df["area"], s=60, alpha=0.7)
    for _, row in df.iterrows():
        ax.annotate(row["name"], (row["population"], row["area"]), fontsize=7, xytext=(4, 4), textcoords="offset points")
    ax.set_title("Population vs Area of First 20 Countries")
    ax.set_xlabel("Population")
    ax.set_ylabel("Area (sq. km)")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    dataframe = fetch_countries()
    print(dataframe.to_string(index=False))
    dataframe.to_csv(CSV_PATH, index=False)
    print(f"\nExported CSV: {CSV_PATH}")
    plot_population_vs_area(dataframe)
    print(f"Saved plot: {PLOT_PATH}")
