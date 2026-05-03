import re


def estimate_tokens(text: str) -> int:
    """A rough token estimate for demo statistics."""
    chinese_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    words = len(re.findall(r"[A-Za-z0-9_]+", text))
    return int(chinese_chars * 0.9 + words * 1.3)
