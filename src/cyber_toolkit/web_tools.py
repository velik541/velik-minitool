from __future__ import annotations

from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


def get_http_headers(url: str) -> dict[str, str]:
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    request = Request(url, headers={"User-Agent": "VelikCyberToolkit/1.0"})

    try:
        with urlopen(request, timeout=10) as response:
            headers = dict(response.headers.items())
            headers["Status"] = str(response.status)
            headers["Final URL"] = response.geturl()
            return headers
    except HTTPError as exc:
        return {
            "Status": str(exc.code),
            "Reason": exc.reason,
            "URL": url,
        }
    except URLError as exc:
        raise ValueError(f"Could not connect to {url}: {exc.reason}") from exc
