"""Text processing utilities."""

import re
from typing import List


def clean_html(html: str) -> str:
    """Remove HTML tags and clean whitespace.

    Args:
        html: HTML string to clean.

    Returns:
        Plain text with HTML removed.
    """
    # Remove script and style elements
    text = re.sub(r"<script[^>]*>.*?</script>", "", html, flags=re.DOTALL)
    text = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.DOTALL)
    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)
    # Decode common HTML entities
    text = text.replace("&amp;", "&")
    text = text.replace("&lt;", "<")
    text = text.replace("&gt;", ">")
    text = text.replace("&quot;", '"')
    text = text.replace("&#39;", "'")
    text = text.replace("&nbsp;", " ")
    # Clean whitespace
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_keywords(text: str, min_length: int = 3) -> List[str]:
    """Extract keywords from text.

    Args:
        text: Text to extract keywords from.
        min_length: Minimum keyword length.

    Returns:
        List of extracted keywords.
    """
    # Common stop words to filter out
    stop_words = {
        "the", "and", "for", "are", "but", "not", "you", "all",
        "can", "had", "her", "was", "one", "our", "out", "has",
        "have", "been", "will", "with", "this", "that", "from",
        "they", "than", "each", "which", "their", "said", "what",
        "about", "would", "make", "like", "just", "over", "such",
    }

    # Tokenize and clean
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    keywords = [
        w for w in words
        if len(w) >= min_length and w not in stop_words
    ]

    # Return unique keywords preserving order
    seen = set()
    unique = []
    for kw in keywords:
        if kw not in seen:
            seen.add(kw)
            unique.append(kw)
    return unique


def calculate_similarity(text1: str, text2: str) -> float:
    """Calculate text similarity using Jaccard similarity.

    Args:
        text1: First text.
        text2: Second text.

    Returns:
        Similarity score between 0 and 1.
    """
    words1 = set(text1.lower().split())
    words2 = set(text2.lower().split())

    if not words1 or not words2:
        return 0.0

    intersection = words1 & words2
    union = words1 | words2

    return len(intersection) / len(union) if union else 0.0
