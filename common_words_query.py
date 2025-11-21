"""Query helpers for finding most common words by media type.

The query can be validated against the provided chunk_1.json sample data.
"""

from collections import Counter
from typing import Dict, List


def most_common_words_by_media_type(db, media_type: str) -> List[Dict[str, int]]:
    """Return the most common words for the given media type.

    Args:
        db: MongoDB database connection.
        media_type: Media type provided by the user (expects "news" or "blog").

    Returns:
        A list of dictionaries with keys "word" and "count", sorted by
        descending frequency and then alphabetically. Includes any words tied
        at the fifth position.

    Raises:
        ValueError: If the supplied media type is not "news" or "blog".
    """

    media_type_normalized = media_type.strip().lower()
    if media_type_normalized not in {"news", "blog"}:
        raise ValueError("Media type must be 'news' or 'blog'.")

    word_counts: Counter[str] = Counter()

    cursor = db.articles.find(
        {"media-type": {"$regex": f"^{media_type_normalized}$", "$options": "i"}},
        {"content": 1},
    )

    for doc in cursor:
        content = doc.get("content", "")

        # Tokenize without regex or helper functions: replace non-alpha characters
        # with spaces, split, and count lowercase alphabetic words.
        cleaned = "".join(char.lower() if char.isalpha() else " " for char in content)
        word_counts.update(cleaned.split())

    if not word_counts:
        return []

    # Sort by count descending then alphabetically.
    sorted_words = sorted(word_counts.items(), key=lambda item: (-item[1], item[0]))

    results: List[Dict[str, int]] = []
    cutoff = None

    for idx, (word, count) in enumerate(sorted_words):
        current = {"word": word, "count": count}

        if idx < 5:
            results.append(current)
            if idx == 4:
                cutoff = count
            continue

        if cutoff is not None and count == cutoff:
            results.append(current)
        else:
            break

    return results