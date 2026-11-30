
from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


def build_baseline_model():
    """
    Creates a baseline text classification model.

    This model learns patterns from labeled human-written
    and AI-generated text.
    """

    word_features = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),
        max_features=100000,
        sublinear_tf=True
    )

    character_features = TfidfVectorizer(
        analyzer="char_wb",
        ngram_range=(3, 5),
        max_features=100000,
        sublinear_tf=True
    )

    combined_features = FeatureUnion([
        ("word_features", word_features),
        ("character_features", character_features)
    ])

    classifier = LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    )

    model = Pipeline([
        ("features", combined_features),
        ("classifier", classifier)
    ])

    return model
