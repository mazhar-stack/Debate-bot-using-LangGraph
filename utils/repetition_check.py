from difflib import SequenceMatcher


def is_repeated_argument(new_text, previous_texts, threshold=0.75):
    """
    Returns True if new_text is too similar to any previous_text.
    Uses sequence similarity (fast, no embeddings).
    """

    for old_text in previous_texts:
        similarity = SequenceMatcher(
            None,
            new_text.lower(),
            old_text.lower()
        ).ratio()

        if similarity >= threshold:
            return True

    return False
