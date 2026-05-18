"""Telegram message formatters."""


def format_facts_for_telegram(facts: list[dict]) -> str:
    """Format facts list for Telegram display."""
    if not facts:
        return "No relevant facts found."
    
    lines = []
    for f in facts[:5]:
        fact_text = f.get("fact", "")
        valid_at = f.get("valid_at")
        if valid_at:
            lines.append(f"• {fact_text} _(as of {valid_at})_")
        else:
            lines.append(f"• {fact_text}")
    
    return "\n".join(lines)


def truncate_for_telegram(text: str, max_length: int = 4096) -> str:
    """Truncate text to fit Telegram's message limit."""
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."
