from __future__ import annotations

import hashlib
import string


def generate_hash(text: str, algorithm: str = "sha256") -> dict[str, str]:
    supported = {
        "md5": hashlib.md5,
        "sha1": hashlib.sha1,
        "sha256": hashlib.sha256,
        "sha512": hashlib.sha512,
    }

    if algorithm not in supported:
        raise ValueError(f"Unsupported algorithm: {algorithm}")

    digest = supported[algorithm](text.encode("utf-8")).hexdigest()

    return {
        "Algorithm": algorithm,
        "Input length": str(len(text)),
        "Hash": digest,
    }


def check_password_strength(password: str) -> dict[str, str]:
    score = 0
    feedback: list[str] = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add special characters.")

    if len(set(password)) < max(4, len(password) // 3):
        feedback.append("Avoid too many repeated characters.")
        score -= 1

    score = max(score, 0)

    if score >= 6:
        rating = "Strong"
    elif score >= 4:
        rating = "Medium"
    else:
        rating = "Weak"

    return {
        "Length": str(len(password)),
        "Score": f"{score}/6",
        "Rating": rating,
        "Feedback": " ".join(feedback) if feedback else "Looks good.",
        "Privacy": "Checked locally. Password was not stored or sent anywhere.",
    }
