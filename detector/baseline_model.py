
from pathlib import Path
import joblib

from detector.preprocessing import preprocess_text

ROOT = Path(__file__).resolve().parent.parent
MODEL_FILE = ROOT / "models" / "baseline_model.joblib"


def predict_text(text: str):
    """
    Predict whether text resembles human-written
    or AI-generated examples.

    Scores are experimental model estimates,
    not proof of authorship.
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

    if not hasattr(model, "predict_proba"):
        raise ValueError(
            "This model does not support probability predictions."
        )

    probabilities = model.predict_proba([cleaned_text])[0]
    classes = list(model.classes_)

    if "ai" not in classes or "human" not in classes:
        raise ValueError(
            f"Unexpected model labels: {classes}"
        )

    ai_score = float(probabilities[classes.index("ai")]) * 100
    human_score = float(probabilities[classes.index("human")]) * 100

    return {
        "prediction": prediction,
        "ai_score": round(ai_score, 2),
        "human_score": round(human_score, 2),
        "status": "experimental"
    }
