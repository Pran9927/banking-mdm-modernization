"""Deterministic field standardization for synthetic banking customer data."""
import re
from datetime import datetime

def normalize_name(value: str) -> str:
    if value is None: return ""
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 ]", " ", value)).strip().upper()

def normalize_email(value: str) -> str:
    return (value or "").strip().lower()

def normalize_phone(value: str) -> str:
    digits = re.sub(r"\D", "", value or "")
    return digits[-10:] if len(digits) >= 10 else digits

def normalize_date(value: str) -> str:
    if not value: return ""
    for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y"):
        try: return datetime.strptime(value.strip(), fmt).date().isoformat()
        except ValueError: pass
    return ""
