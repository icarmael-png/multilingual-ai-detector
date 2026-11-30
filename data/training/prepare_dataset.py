
from pathlib import Path
import pandas as pd
import sys

# Project folders
ROOT = Path(__file__).resolve().parent.parent
DATA_FOLDER = ROOT / "data"

INPUT_FILE = DATA_FOLDER / "dataset.csv"
OUTPUT_FILE = DATA_FOLDER / "cleaned_dataset.csv"

REQUIRED_COLUMNS = [
    "text",
    "label",
    "language",
    "group_id",
    "genre",
    "generator"
]

VALID_LABELS = {"human", "ai"}
VALID_LANGUAGES = {"en", "fil", "tl_en"}


def prepare_dataset():
    print("\nNEUROSCAN DATASET PREPARATION")
    print("=" * 40)

    if not INPUT_FILE.exists():
        print("ERROR: dataset.csv was not found.")
        print("Place your labeled CSV file inside the data folder.")
        return

    df = pd.read_csv(INPUT_FILE)

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    # Keep only required columns
    df = df[REQUIRED_COLUMNS].copy()

    # Clean text fields
    for column in REQUIRED_COLUMNS:
        df[column] = df[column].fillna("").astype(str).str.strip()

    df["label"] = df["label"].str.lower()
    df["language"] = df["language"].str.lower()

    # Remove empty text
    df = df[df["text"] != ""]

    # Keep only valid labels and languages
    df = df[df["label"].isin(VALID_LABELS)]
    df = df[df["language"].isin(VALID_LANGUAGES)]

    # Remove duplicate text
    df = df.drop_duplicates(subset=["text"])

    if df.empty:
        print("ERROR: No valid dataset entries found.")
        return

    # Save cleaned dataset
    DATA_FOLDER.mkdir(parents=True, exist_ok=True)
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
