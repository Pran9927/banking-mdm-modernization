"""Transparent candidate matching rules for the reference implementation."""
def match_score(a: dict, b: dict) -> int:
    score = 0
    if a.get("email") and a.get("email") == b.get("email"): score += 60
    if a.get("phone") and a.get("phone") == b.get("phone"): score += 25
    if a.get("full_name") and a.get("full_name") == b.get("full_name"): score += 15
    return score

def are_candidates(a: dict, b: dict, threshold: int = 60) -> bool:
    return match_score(a, b) >= threshold
