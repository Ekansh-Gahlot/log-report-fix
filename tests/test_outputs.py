import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")

# Expected values, computed from the fixed environment/access.log (6 lines,
# 3 distinct client IPs, /index.html requested 3 times vs. 2 for /about.html
# and 1 for /api/login).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


@pytest.fixture(scope="module")
def report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    return json.loads(REPORT_PATH.read_text())


def test_report_is_valid_json(report):
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert isinstance(report, dict)


def test_total_requests_correct(report):
    """Criterion 2: total_requests equals the total number of requests in the log."""
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS


def test_unique_ips_correct(report):
    """Criterion 3: unique_ips equals the number of distinct client IPs in the log."""
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS


def test_top_path_correct(report):
    """Criterion 4: top_path equals the single most frequently requested path."""
    assert report.get("top_path") == EXPECTED_TOP_PATH
