"""Evaluate two Linux controls from saved lab evidence."""

import csv
import re
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parent / "evidence" / "linux"


def read_evidence(filename):
    """Read a captured file, or return empty text if unavailable."""
    try:
        return (EVIDENCE / filename).read_text()
    except (OSError, UnicodeError):
        return ""


def check_patching():
    """Evaluate the count of pending standard security updates."""
    text = read_evidence("patch-status.txt")
    counts = re.findall(
        r"^(\d+) of these updates are (?:standard )?security updates\.$",
        text,
        re.MULTILINE,
    )
    if len(counts) != 1:
        return "Inconclusive", "No unique security-update count in evidence."

    count = int(counts[0])
    return ("Pass" if count == 0 else "Fail"), f"{count} pending security updates."


def check_logging():
    """Evaluate the audit service's reported state."""
    lines = read_evidence("auditd-status.txt").splitlines()
    load = [line for line in lines if line.startswith("LoadState=")]
    active = [line for line in lines if line.startswith("ActiveState=")]
    if len(load) != 1 or len(active) != 1:
        return "Inconclusive", "Missing or ambiguous service status."

    if load == ["LoadState=loaded"] and active == ["ActiveState=active"]:
        return "Pass", "auditd is loaded and active."
    if load == ["LoadState=not-found"] and active == ["ActiveState=inactive"]:
        return "Fail", "auditd service unit is missing and inactive."
    if load == ["LoadState=loaded"] and active[0] in {
        "ActiveState=inactive", "ActiveState=failed"
    }:
        return "Fail", f"auditd reports {active[0]}."

    return "Inconclusive", "Unexpected service state."


def main():
    """Write the two test results to a CSV."""
    rows = [
        ("PM-01", *check_patching(), "patch-status.txt"),
        ("LG-01", *check_logging(), "auditd-status.txt"),
    ]
    output = EVIDENCE / "results.csv"
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["control_id", "result", "observation", "evidence"])
        writer.writerows(rows)

    for control, result, observation, _ in rows:
        print(f"{control}: {result}. {observation}")


if __name__ == "__main__":
    main()