
from pathlib import Path
import joblib

from detector.preprocessing import preprocess_text

ROOT = Path(__file__).resolve().parent.parent
MODEL_FILE = ROOT / "models" / "baseline_model.joblib"


def predict_text(text: str):
    """
    Experimental AI/human text classifier.
    Returns class probabilities when supported by the model.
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
            "This model does not support probability estimates."
        )

    probabilities = model.predict_proba([cleaned_text])[0]
    classes = list(model.classes_)

    ai_index = classes.index("ai")
    human_index = classes.index("human")

    ai_score = float(probabilities[ai_index]) * 100
    human_score = float(probabilities[human_index]) * 100

    return {
        "prediction": prediction,
        "ai_score": ai_score,
        "human_score": human_score,
        "status": "experimental"
    }
