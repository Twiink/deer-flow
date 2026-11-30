"""Formatting helpers for upload summaries shown to the model."""

from collections import Counter
from collections.abc import Iterable


def format_extension_counts(extensions: Iterable[str]) -> str:
    """Format normalized extension labels; callers own untrusted-text neutralization."""
    counts = Counter(extensions)
    return ", ".join(f"{count} {extension}" for extension, count in sorted(counts.items()))
