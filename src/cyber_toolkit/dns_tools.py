from __future__ import annotations

import socket


def resolve_dns(domain: str) -> dict[str, str]:
    domain = domain.strip().replace("https://", "").replace("http://", "").split("/")[0]

    if not domain:
        raise ValueError("Domain cannot be empty.")

    try:
        hostname, aliases, addresses = socket.gethostbyname_ex(domain)
    except socket.gaierror as exc:
        raise ValueError(f"DNS resolution failed for {domain}") from exc

    return {
        "Domain": domain,
        "Canonical hostname": hostname,
        "Aliases": ", ".join(aliases) if aliases else "None",
        "IP addresses": ", ".join(addresses),
    }
