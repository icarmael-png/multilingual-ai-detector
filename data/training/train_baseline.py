
from pathlib import Path
import joblib
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit
from sklearn.metrics import classification_report, confusion_matrix

import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from detector.baseline_model import build_baseline_model
from detector.preprocessing import preprocess_text


ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "cleaned_dataset.csv"
MODEL_DIR = ROOT / "models"
MODEL_FILE = MODEL_DIR / "baseline_model.joblib"


def train():
    print("\nNEUROSCAN BASELINE TRAINING")
    print("=" * 45)

    if not DATA_FILE.exists():
        print("ERROR: cleaned_dataset.csv not found.")
        print("Run prepare_dataset.py first.")
        return

    df = pd.read_csv(DATA_FILE)

    required = {"text", "label", "group_id"}
    if not required.issubset(df.columns):
        print("ERROR: Dataset is missing required columns.")
        return

    df = df.dropna(subset=["text", "label", "group_id"])
    df["text"] = df["text"].astype(str).apply(preprocess_text)
    df["label"] = df["label"].astype(str).str.lower()
    df["group_id"] = df["group_id"].astype(str)

    df = df[df["label"].isin(["human", "ai"])]
    df = df[df["text"].str.len() > 0]

    if df["label"].nunique() != 2:
        print("ERROR: Dataset needs both human and ai examples.")
        return

    if len(df) < 100 or df["group_id"].nunique() < 10:
        print("NOT ENOUGH DATA TO TRAIN.")
        print("For this initial experiment, add at least:")
        print("- 100 labeled samples")
        print("- 10 distinct group IDs")
        print("More data will be needed for meaningful evaluation.")
        return

    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.2,
        random_state=42
    )

    train_idx, test_idx = next(
        splitter.split(df, df["label"], groups=df["group_id"])
    )

    train_df = df.iloc[train_idx]
    test_df = df.iloc[test_idx]

    if train_df["label"].nunique() != 2:
        print("ERROR: Training split must contain both labels.")
        return

    if test_df["label"].nunique() != 2:
        print("ERROR: Test split must contain both labels.")
        return

    model = build_baseline_model()

    print("Training model...")
    model.fit(train_df["text"], train_df["label"])

    predictions = model.predict(test_df["text"])

    print("\nEVALUATION RESULTS")
    print("-" * 45)
    print(classification_report(
        test_df["label"],
        predictions,
        zero_division=0
    ))

    print("Confusion matrix:")
    print(confusion_matrix(
        test_df["label"],
        predictions,
        labels=["human", "ai"]
    ))

    MODEL_DIR.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_FILE)

    print("\nModel saved to:", MODEL_FILE)
    print("Training completed.")
    print("These results are experimental, not proof of authorship.")


if __name__ == "__main__":
    train()
