#!/usr/bin/env python3
"""One-line description of what this script does.

Usage:
    python3 main.py <input>
    python3 main.py <input> --json
"""

import argparse
import json
import sys


def analyze(input_path: str) -> list[dict]:
    """Main analysis logic. Returns a list of findings."""
    findings = []

    # TODO: Implement your analysis here
    # Each finding should be a dict with at least:
    #   - severity: "critical", "warning", or "info"
    #   - message: description of the finding
    #   - fix: suggested fix (or None)

    findings.append({
        "severity": "info",
        "message": f"Analyzed {input_path}",
        "fix": None,
    })

    return findings


def format_human(findings: list[dict]) -> str:
    """Format findings for human reading."""
    lines = []
    for f in findings:
        prefix = f"[{f['severity'].upper()}]"
        lines.append(f"{prefix} {f['message']}")
        if f.get("fix"):
            lines.append(f"  Fix: {f['fix']}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="One-line description"
    )
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument("--json", action="store_true", dest="json_output",
                        help="Output as JSON")

    args = parser.parse_args()
    findings = analyze(args.input)

    if args.json_output:
        print(json.dumps({"findings": findings}, indent=2))
    else:
        print(format_human(findings))

    has_issues = any(f["severity"] in ("critical", "warning") for f in findings)
    sys.exit(1 if has_issues else 0)


if __name__ == "__main__":
    main()
