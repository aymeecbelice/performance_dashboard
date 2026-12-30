"""ID helpers shared by all extracts."""


def normalizar_shop_id(value):
    """Return shop_id as text without scientific notation or a trailing .0."""
    if value is None:
        return None
    text = str(value).strip()
    if not text or text.lower() == "nan":
        return None
    if text.endswith(".0") and text[:-2].isdigit():
        text = text[:-2]
    return text

