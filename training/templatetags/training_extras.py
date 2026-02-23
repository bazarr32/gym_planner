from django import template

register = template.Library()


@register.filter
def difficulty_stars(value: str) -> str:
    """
    Converts difficulty string to star rating.
    beginner -> ★
    intermediate -> ★★
    advanced -> ★★★
    """
    mapping = {
        "beginner": "★",
        "intermediate": "★★",
        "advanced": "★★★",
    }
    return mapping.get(str(value).lower(), "")