"""Verifier tests for the log-report task.

Each test corresponds to exactly one numbered success criterion in instruction.md.
The access.log fixture has 6 requests from 3 unique IPs; /index.html is the top path.
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    assert REPORT.exists(), "report.json not found at /app/report.json"
    with REPORT.open() as f:
        return json.load(f)


def test_total_requests():
    """Success criterion 1: total_requests equals the number of log lines (6)."""
    data = _load()
    assert "total_requests" in data, "report.json missing key 'total_requests'"
    assert data["total_requests"] == 6, (
        f"Expected total_requests=6, got {data['total_requests']}"
    )


def test_unique_ips():
    """Success criterion 2: unique_ips equals the number of distinct client IPs (3)."""
    data = _load()
    assert "unique_ips" in data, "report.json missing key 'unique_ips'"
    assert data["unique_ips"] == 3, (
        f"Expected unique_ips=3, got {data['unique_ips']}"
    )


def test_top_path():
    """Success criterion 3: top_path is the most-requested URL path (/index.html)."""
    data = _load()
    assert "top_path" in data, "report.json missing key 'top_path'"
    assert data["top_path"] == "/index.html", (
        f"Expected top_path='/index.html', got {data['top_path']!r}"
    )
