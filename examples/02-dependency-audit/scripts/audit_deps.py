#!/usr/bin/env python3
"""Audit project dependencies for common issues.

Scans package.json, requirements.txt, or go.mod for problems like
missing lock files, wildcard versions, and deprecated packages.

Usage:
    python3 audit_deps.py /path/to/project
    python3 audit_deps.py /path/to/project --json
    python3 audit_deps.py /path/to/project --ecosystem node
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path


# Known deprecated packages (subset - extend via references/deprecated-packages.md)
DEPRECATED = {
    "node": {
        "request": "Use 'node-fetch' or 'undici' instead",
        "express-validator-legacy": "Use 'express-validator' v6+",
        "node-uuid": "Use 'uuid' package instead",
        "nomnom": "Use 'commander' or 'yargs' instead",
        "istanbul": "Use 'nyc' or 'c8' instead",
        "tslint": "Use 'eslint' with typescript-eslint instead",
        "popper.js": "Use '@popperjs/core' instead",
    },
    "python": {
        "nose": "Use 'pytest' instead",
        "optparse": "Use 'argparse' (stdlib) instead",
        "imp": "Use 'importlib' instead",
        "pycrypto": "Use 'pycryptodome' or 'cryptography' instead",
        "fabric": "Use 'fabric2' instead (if on v1)",
    },
    "go": {
        "github.com/pkg/errors": "Use standard 'errors' and 'fmt.Errorf' with %%w (Go 1.13+)",
        "io/ioutil": "Use 'io' and 'os' directly (Go 1.16+)",
    },
}


def detect_ecosystem(project_path: Path) -> str | None:
    """Detect the project ecosystem from files present."""
    if (project_path / "package.json").exists():
        return "node"
    if (project_path / "requirements.txt").exists():
        return "python"
    if (project_path / "pyproject.toml").exists():
        return "python"
    if (project_path / "go.mod").exists():
        return "go"
    return None


def audit_node(project_path: Path) -> list[dict]:
    """Audit a Node.js project."""
    findings = []
    pkg_path = project_path / "package.json"

    if not pkg_path.exists():
        return [{"severity": "error", "message": "No package.json found", "fix": "Run 'npm init' to create one"}]

    with open(pkg_path) as f:
        try:
            pkg = json.load(f)
        except json.JSONDecodeError as e:
            return [{"severity": "critical", "message": f"Invalid package.json: {e}", "fix": "Fix the JSON syntax"}]

    # Check lock file
    has_lock = (project_path / "package-lock.json").exists() or (project_path / "yarn.lock").exists() or (project_path / "pnpm-lock.yaml").exists()
    if not has_lock:
        findings.append({
            "severity": "critical",
            "message": "No lock file found (package-lock.json, yarn.lock, or pnpm-lock.yaml)",
            "fix": "Run 'npm install' to generate package-lock.json",
        })

    # Check dependencies
    for dep_type in ["dependencies", "devDependencies"]:
        deps = pkg.get(dep_type, {})
        for name, version in deps.items():
            # Wildcard versions
            if version in ("*", "latest"):
                findings.append({
                    "severity": "critical",
                    "message": f"{dep_type}.{name} uses wildcard version '{version}'",
                    "fix": f"Pin to a specific version range, e.g., '^1.0.0'",
                })

            # Overly broad ranges
            elif version.startswith(">=") and "<" not in version:
                findings.append({
                    "severity": "warning",
                    "message": f"{dep_type}.{name} has unbounded range '{version}'",
                    "fix": "Add an upper bound or use '^' or '~' prefix",
                })

            # Deprecated packages
            if name in DEPRECATED["node"]:
                findings.append({
                    "severity": "warning",
                    "message": f"{dep_type}.{name} is deprecated",
                    "fix": DEPRECATED["node"][name],
                })

    # Dependency count info
    dep_count = len(pkg.get("dependencies", {}))
    dev_count = len(pkg.get("devDependencies", {}))
    findings.append({
        "severity": "info",
        "message": f"Found {dep_count} dependencies and {dev_count} devDependencies",
        "fix": None,
    })

    return findings


def audit_python(project_path: Path) -> list[dict]:
    """Audit a Python project."""
    findings = []
    req_path = project_path / "requirements.txt"

    if not req_path.exists():
        return [{"severity": "info", "message": "No requirements.txt found", "fix": "Run 'pip freeze > requirements.txt' to create one"}]

    with open(req_path) as f:
        lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    dep_count = 0
    seen = set()

    for line in lines:
        # Skip options like --index-url
        if line.startswith("-"):
            continue

        # Extract package name
        match = re.match(r"^([a-zA-Z0-9_-]+)", line)
        if not match:
            continue

        name = match.group(1).lower()
        dep_count += 1

        # Duplicates
        if name in seen:
            findings.append({
                "severity": "warning",
                "message": f"Duplicate entry for '{name}'",
                "fix": "Remove the duplicate line from requirements.txt",
            })
        seen.add(name)

        # Unpinned
        if "==" not in line and ">=" not in line and "<=" not in line:
            findings.append({
                "severity": "warning",
                "message": f"'{name}' has no version pin",
                "fix": f"Pin with '==', e.g., '{name}==1.0.0'",
            })

        # Deprecated
        if name in DEPRECATED["python"]:
            findings.append({
                "severity": "warning",
                "message": f"'{name}' is deprecated",
                "fix": DEPRECATED["python"][name],
            })

    findings.append({
        "severity": "info",
        "message": f"Found {dep_count} dependencies",
        "fix": None,
    })

    return findings


def audit_go(project_path: Path) -> list[dict]:
    """Audit a Go project."""
    findings = []
    mod_path = project_path / "go.mod"

    if not mod_path.exists():
        return [{"severity": "error", "message": "No go.mod found", "fix": "Run 'go mod init' to create one"}]

    # Check go.sum
    if not (project_path / "go.sum").exists():
        findings.append({
            "severity": "critical",
            "message": "No go.sum found",
            "fix": "Run 'go mod tidy' to generate go.sum",
        })

    with open(mod_path) as f:
        content = f.read()

    # Count dependencies
    requires = re.findall(r"require\s+\(([^)]+)\)", content, re.DOTALL)
    dep_count = 0
    for block in requires:
        for line in block.strip().split("\n"):
            line = line.strip()
            if line and not line.startswith("//"):
                dep_count += 1
                # Check deprecated
                for dep_name, fix in DEPRECATED["go"].items():
                    if dep_name in line:
                        findings.append({
                            "severity": "warning",
                            "message": f"'{dep_name}' is deprecated",
                            "fix": fix,
                        })

    # Single-line requires
    single_requires = re.findall(r"^require\s+(\S+)", content, re.MULTILINE)
    dep_count += len(single_requires)

    findings.append({
        "severity": "info",
        "message": f"Found {dep_count} dependencies",
        "fix": None,
    })

    return findings


def format_human(findings: list[dict], ecosystem: str) -> str:
    """Format findings for human reading."""
    lines = [f"Dependency Audit ({ecosystem})", "=" * 40, ""]

    by_severity = {"critical": [], "warning": [], "info": []}
    for f in findings:
        by_severity.get(f["severity"], []).append(f)

    for severity in ["critical", "warning", "info"]:
        items = by_severity[severity]
        if not items:
            continue
        lines.append(f"[{severity.upper()}]")
        for item in items:
            lines.append(f"  - {item['message']}")
            if item.get("fix"):
                lines.append(f"    Fix: {item['fix']}")
        lines.append("")

    critical_count = len(by_severity["critical"])
    warning_count = len(by_severity["warning"])

    if critical_count == 0 and warning_count == 0:
        lines.append("No issues found. Dependencies look healthy.")
    else:
        lines.append(f"Summary: {critical_count} critical, {warning_count} warnings")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Audit project dependencies for common issues"
    )
    parser.add_argument("path", help="Project directory to scan")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Output results as JSON")
    parser.add_argument("--ecosystem", choices=["node", "python", "go"], help="Force ecosystem (auto-detected by default)")

    args = parser.parse_args()
    project_path = Path(args.path).resolve()

    if not project_path.is_dir():
        print(f"Error: '{args.path}' is not a directory", file=sys.stderr)
        sys.exit(2)

    ecosystem = args.ecosystem or detect_ecosystem(project_path)
    if not ecosystem:
        print(f"Error: Could not detect ecosystem in '{args.path}'. Use --ecosystem to specify.", file=sys.stderr)
        sys.exit(2)

    auditors = {"node": audit_node, "python": audit_python, "go": audit_go}
    findings = auditors[ecosystem](project_path)

    if args.json_output:
        output = {
            "ecosystem": ecosystem,
            "path": str(project_path),
            "findings": findings,
            "summary": {
                "critical": sum(1 for f in findings if f["severity"] == "critical"),
                "warning": sum(1 for f in findings if f["severity"] == "warning"),
                "info": sum(1 for f in findings if f["severity"] == "info"),
            },
        }
        print(json.dumps(output, indent=2))
    else:
        print(format_human(findings, ecosystem))

    has_issues = any(f["severity"] in ("critical", "warning") for f in findings)
    sys.exit(1 if has_issues else 0)


if __name__ == "__main__":
    main()
