from __future__ import annotations

import re
from pathlib import Path

IPV4_PATTERN = re.compile(
    r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b"
)
URL_PATTERN = re.compile(r"\bhttps?://[^\s<>\"]+", re.IGNORECASE)
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
DOMAIN_PATTERN = re.compile(
    r"\b(?:[a-zA-Z0-9-]{1,63}\.)+(?:com|net|org|io|co|ru|az|il|dev|app|info|biz|me|cloud)\b",
    re.IGNORECASE,
)
HASH_PATTERN = re.compile(r"\b[a-fA-F0-9]{32}\b|\b[a-fA-F0-9]{40}\b|\b[a-fA-F0-9]{64}\b")


def _unique_sorted(items: list[str]) -> list[str]:
    return sorted(set(item.strip().rstrip(".,);]") for item in items if item.strip()))


def extract_iocs_from_text(text: str) -> dict[str, list[str]]:
    """Extract common indicators from text/logs for defensive analysis."""
    urls = _unique_sorted(URL_PATTERN.findall(text))
    emails = _unique_sorted(EMAIL_PATTERN.findall(text))
    ips = _unique_sorted(IPV4_PATTERN.findall(text))
    hashes = _unique_sorted(HASH_PATTERN.findall(text))

    # Remove domains that are part of email addresses to keep results cleaner.
    raw_domains = DOMAIN_PATTERN.findall(text)
    email_domains = {email.split("@", 1)[1].lower() for email in emails if "@" in email}
    domains = [
        domain.lower()
        for domain in raw_domains
        if domain.lower() not in email_domains
    ]

    return {
        "IPv4": ips,
        "Domains": _unique_sorted(domains),
        "URLs": urls,
        "Emails": emails,
        "Hashes": hashes,
    }


def extract_iocs_from_file(path: Path) -> dict[str, str]:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    text = path.read_text(encoding="utf-8", errors="ignore")
    result = extract_iocs_from_text(text)

    return {
        "File": str(path),
        "IPv4 count": str(len(result["IPv4"])),
        "Domains count": str(len(result["Domains"])),
        "URLs count": str(len(result["URLs"])),
        "Emails count": str(len(result["Emails"])),
        "Hashes count": str(len(result["Hashes"])),
        "IPv4": ", ".join(result["IPv4"]) if result["IPv4"] else "None",
        "Domains": ", ".join(result["Domains"]) if result["Domains"] else "None",
        "URLs": ", ".join(result["URLs"]) if result["URLs"] else "None",
        "Emails": ", ".join(result["Emails"]) if result["Emails"] else "None",
        "Hashes": ", ".join(result["Hashes"]) if result["Hashes"] else "None",
    }
