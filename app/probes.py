import socket
import time
from typing import Any
import httpx


def probe_tcp(host: str, port: int, timeout: float = 3.0) -> dict[str, Any]:
    start = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            return {
                "target": f"{host}:{port}",
                "protocol": "tcp",
                "reachable": True,
                "latency_ms": latency_ms,
                "error": None,
            }
    except OSError as exc:
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "target": f"{host}:{port}",
            "protocol": "tcp",
            "reachable": False,
            "latency_ms": latency_ms,
            "error": str(exc),
        }


def probe_http(url: str, timeout: float = 5.0) -> dict[str, Any]:
    start = time.perf_counter()
    try:
        with httpx.Client(timeout=timeout, follow_redirects=True) as client:
            response = client.get(url)
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "target": url,
            "protocol": "http",
            "reachable": response.status_code < 500,
            "status_code": response.status_code,
            "latency_ms": latency_ms,
            "error": None,
        }
    except httpx.HTTPError as exc:
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "target": url,
            "protocol": "http",
            "reachable": False,
            "status_code": None,
            "latency_ms": latency_ms,
            "error": str(exc),
        }
