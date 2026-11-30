
from pathlib import Path
import joblib

from detector.preprocessing import preprocess_text

ROOT = Path(__file__).resolve().parent.parent
MODEL_FILE = ROOT / "models" / "baseline_model.joblib"


def predict_text(text: str):
    """
    Predict whether text resembles examples
    labeled human or AI in the training dataset.

    This is an experimental classifier, not proof of authorship.
    """

    if not text or not text.strip():
        raise ValueError("Please enter some text.")

    if not MODEL_FILE.exists():
        raise FileNotFoundError(
            "The model has not been trained yet."
        )

    model = joblib.load(MODEL_FILE)
    cleaned_text = preprocess_text(text)

    prediction = model.predict([cleaned_text])[0]

    return {
        "prediction": prediction,
        "status": "experimental"
    }
