from __future__ import annotations

from pathlib import Path


SUSPICIOUS_KEYWORDS = [
    "failed",
    "failure",
    "denied",
    "unauthorized",
    "invalid password",
    "error",
    "warning",
    "critical",
    "timeout",
    "refused",
    "malware",
    "exploit",
]


def analyze_log_file(path: Path) -> dict[str, str]:
    if not path.exists():
        raise FileNotFoundError(f"Log file does not exist: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()

    suspicious_lines = []
    keyword_hits = {keyword: 0 for keyword in SUSPICIOUS_KEYWORDS}

    for line in lines:
        lower_line = line.lower()
        for keyword in SUSPICIOUS_KEYWORDS:
            if keyword in lower_line:
                keyword_hits[keyword] += 1
                suspicious_lines.append(line)
                break

    top_keywords = {
        keyword: count for keyword, count in keyword_hits.items() if count > 0
    }

    return {
        "File": str(path),
        "Total lines": str(len(lines)),
        "Suspicious lines": str(len(suspicious_lines)),
        "Keyword hits": str(top_keywords) if top_keywords else "None",
        "First suspicious event": suspicious_lines[0] if suspicious_lines else "None",
    }
