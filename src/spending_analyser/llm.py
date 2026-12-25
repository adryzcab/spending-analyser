from typing import List, Optional


def build_prompt(description: str, categories: List[str]) -> str:
    """Build a prompt asking for the category of one bank transactions."""
    category_list = "\n".join(f"- {category}" for category in categories)
    return(
        "Categorise this bank transaction from a UK current account.\n\n"
        f"Transaction description: {description}\n\n"
        "Choose exactly one of these categories:\n"
        f"{category_list}\n\n"
        "Reply with only the category name, exactly as written above, "
        "and nothing else."
    )

def parse_reply(reply: str, categories: List[str]) -> Optional[str]:
    """Turn an LLM reply into an exact category name, or None if it is not one."""
    cleaned = reply.strip().rstrip(".").strip()
    for category in categories:
        if category.lower() == cleaned.lower():
            return category
    return None