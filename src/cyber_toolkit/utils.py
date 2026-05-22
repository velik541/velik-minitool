from __future__ import annotations

from typing import Any


def print_section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


def print_error(message: str) -> None:
    print(f"\n[ERROR] {message}")


def print_key_value_table(data: dict[str, Any]) -> None:
    if not data:
        print("No data.")
        return

    max_key_len = max(len(str(key)) for key in data.keys())
    for key, value in data.items():
        print(f"{str(key).ljust(max_key_len)} : {value}")


def parse_ports(raw_ports: str) -> list[int]:
    ports: list[int] = []

    for item in raw_ports.split(","):
        item = item.strip()
        if not item:
            continue

        if not item.isdigit():
            raise ValueError(f"Invalid port value: {item}")

        port = int(item)
        if port < 1 or port > 65535:
            raise ValueError(f"Port out of range: {port}")

        ports.append(port)

    if not ports:
        raise ValueError("No valid ports provided.")

    return sorted(set(ports))
