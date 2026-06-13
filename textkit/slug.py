import re


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    return re.sub(r"\s+", "-", text.strip().lower())
