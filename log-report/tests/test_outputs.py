import json
import re
from collections import Counter
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")


def load_report():
    assert REPORT_PATH.exists(), "Expected report at /app/report.json"

    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def read_log_entries():
    return [
        line.strip()
        for line in ACCESS_LOG_PATH.read_text(
            encoding="utf-8"
        ).splitlines()
        if line.strip()
    ]


def extract_path(line):
    match = re.search(r'"[A-Z]+ (\S+) HTTP/\d(?:\.\d)?"', line)
    assert match is not None, f"Could not parse request path: {line}"
    return match.group(1)


def test_report_is_valid_json_object():
    report = load_report()
    assert isinstance(report, dict)


def test_total_requests():
    report = load_report()
    expected_total = len(read_log_entries())
    assert report.get("total_requests") == expected_total


def test_unique_ips():
    report = load_report()
    expected_unique_ips = len(
        {line.split()[0] for line in read_log_entries()}
    )
    assert report.get("unique_ips") == expected_unique_ips


def test_top_path():
    report = load_report()
    path_counts = Counter(
        extract_path(line) for line in read_log_entries()
    )
    expected_top_path = path_counts.most_common(1)[0][0]
    assert report.get("top_path") == expected_top_path
