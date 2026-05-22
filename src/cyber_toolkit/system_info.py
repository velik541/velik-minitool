from __future__ import annotations

import os
import platform
import socket


def get_system_info() -> dict[str, str]:
    return {
        "Hostname": socket.gethostname(),
        "OS": platform.system(),
        "OS release": platform.release(),
        "OS version": platform.version(),
        "Architecture": platform.machine(),
        "Python version": platform.python_version(),
        "Current user": os.getenv("USER") or os.getenv("USERNAME") or "Unknown",
        "CPU": platform.processor() or "Unknown",
    }
