def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    return text.strip().lower().replace(" ", "-")
