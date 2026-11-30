import re
import unicodedata


def preprocess_text(text: str) -> str:
    """
    Normalize text before sending it to a detection model.
    Preserves punctuation and sentence structure.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Remove invisible control characters
    text = "".join(
        char for char in text
        if unicodedata.category(char) != "Cc" or char in "\n\t"
    )

    # Standardize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove extra spaces while preserving paragraphs
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
