
from pathlib import Path
import pandas as pd

# Project root
ROOT = Path(__file__).resolve().parent.parent.parent
DATA_FOLDER = ROOT / "data"

INPUT_FILE = DATA_FOLDER / "neuroscan_dataset.csv"
OUTPUT_FILE = DATA_FOLDER / "cleaned_dataset.csv"

REQUIRED_COLUMNS = [
    "text", "label", "language",
    "group_id", "genre", "generator"
]

VALID_LABELS = {"human", "ai"}
VALID_LANGUAGES = {"en", "fil", "tl_en"}


def prepare_dataset():
    print("\nNEUROSCAN DATASET PREPARATION")
    print("=" * 40)

    if not INPUT_FILE.exists():
        print("ERROR: neuroscan_dataset.csv was not found.")
        return

    df = pd.read_csv(INPUT_FILE)

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        print("Missing columns:", missing)
        return

    df = df[REQUIRED_COLUMNS].copy()

    for column in REQUIRED_COLUMNS:
        df[column] = df[column].fillna("").astype(str).str.strip()

    df["label"] = df["label"].str.lower()
    df["language"] = df["language"].str.lower()

    df = df[df["text"] != ""]
    df = df[df["label"].isin(VALID_LABELS)]
    df = df[df["language"].isin(VALID_LANGUAGES)]

    df = df.drop_duplicates(subset=["text"])

    if df.empty:
        print("ERROR: No valid dataset entries found.")
        return

    df.to_csv(OUTPUT_FILE, index=False)

    print("\nDATASET SUMMARY")
    print("-" * 40)
    print("Total valid samples:", len(df))
    print("\nLabels:")
    print(df["label"].value_counts().to_string())
    print("\nLanguages:")
    print(df["language"].value_counts().to_string())
    print("\nSaved to:", OUTPUT_FILE)
    print("Dataset preparation completed!")


if __name__ == "__main__":
    prepare_dataset()
