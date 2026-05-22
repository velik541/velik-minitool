from __future__ import annotations

import platform
import socket
import subprocess


def ping_host(host: str, count: int = 4) -> str:
    if count < 1 or count > 10:
        raise ValueError("Ping count must be between 1 and 10.")

    system = platform.system().lower()
    count_flag = "-n" if "windows" in system else "-c"

    command = ["ping", count_flag, str(count), host]

    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return f"Ping to {host} timed out."

    output = completed.stdout.strip() or completed.stderr.strip()
    return output


def check_ports(host: str, ports: list[int], timeout: float = 1.5) -> list[dict[str, object]]:
    results: list[dict[str, object]] = []

    for port in ports:
        is_open = False

        try:
            with socket.create_connection((host, port), timeout=timeout):
                is_open = True
        except OSError:
            is_open = False

        results.append(
            {
                "host": host,
                "port": port,
                "open": is_open,
            }
        )

    return results
