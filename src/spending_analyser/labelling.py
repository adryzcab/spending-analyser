from typing import List, Optional



def resolve_answer(
        answer: str,
        current: str,
        categories: List[str],
        suggestion: Optional[str] = None,
) -> Optional[str]:
    """Turn a typed answer into a category.
    
    Empty input keeps the current category, and "a" accepts the model's suggestion.
    Matching ignores case. Returns None is the answer isn't a known category,
    or if "a" is typed when there is no suggestion.
    """
    answer = answer.strip()
    if answer == "":
        return current
    if answer.lower() == "a":
        return suggestion
    for category in categories:
        if category.lower() == answer.lower():
            return category
    return None