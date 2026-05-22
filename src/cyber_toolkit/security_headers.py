from __future__ import annotations

from cyber_toolkit.web_tools import get_http_headers


RECOMMENDED_HEADERS = {
    "strict-transport-security": "Helps enforce HTTPS connections.",
    "content-security-policy": "Helps reduce XSS and data injection risks.",
    "x-frame-options": "Helps reduce clickjacking risks.",
    "x-content-type-options": "Helps prevent MIME-sniffing issues.",
    "referrer-policy": "Controls how much referrer data is shared.",
    "permissions-policy": "Limits browser features available to the page.",
}


def check_security_headers(url: str) -> dict[str, str]:
    headers = get_http_headers(url)
    normalized = {key.lower(): value for key, value in headers.items()}

    missing = []
    present = []

    for header, description in RECOMMENDED_HEADERS.items():
        if header in normalized:
            present.append(header)
        else:
            missing.append(f"{header} ({description})")

    score = len(present)
    max_score = len(RECOMMENDED_HEADERS)

    if score == max_score:
        rating = "Excellent"
    elif score >= 4:
        rating = "Good"
    elif score >= 2:
        rating = "Medium"
    else:
        rating = "Weak"

    return {
        "URL": headers.get("Final URL", url),
        "HTTP status": headers.get("Status", "Unknown"),
        "Security score": f"{score}/{max_score}",
        "Rating": rating,
        "Present headers": ", ".join(present) if present else "None",
        "Missing headers": " | ".join(missing) if missing else "None",
        "Note": "This is a basic defensive header check, not a full security audit.",
    }
