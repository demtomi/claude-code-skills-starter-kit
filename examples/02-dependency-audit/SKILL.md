---
name: "dependency-audit"
description: "Audit project dependencies for common issues. Use when the user asks to check dependencies, audit packages, review outdated packages, or find dependency problems."
metadata:
  version: 1.0.0
  author: "Your Name"
  category: "developer-tools"
---

# Dependency Audit

Scan project dependency files for common issues: missing lock files, pinning problems, deprecated packages, and security anti-patterns.

## When to Use

- User asks to audit or check dependencies
- User mentions outdated packages or dependency issues
- User wants to review their package.json or requirements.txt health

## Supported Ecosystems

- **Node.js**: package.json, package-lock.json
- **Python**: requirements.txt, pyproject.toml
- **Go**: go.mod, go.sum

## How It Works

1. Run the audit script to scan dependency files:
   ```
   python3 scripts/audit_deps.py <project-directory>
   ```

2. For JSON output (useful for CI/CD):
   ```
   python3 scripts/audit_deps.py <project-directory> --json
   ```

3. Review the findings and present them to the user organized by severity.

## What It Checks

**Critical:**
- Missing lock files (package-lock.json, go.sum)
- Wildcard version ranges (`*` or `latest`)
- Known deprecated packages (see references/deprecated-packages.md)

**Warning:**
- Overly broad version ranges (`>=` without upper bound)
- Dev dependencies in production dependency lists
- Duplicate entries

**Info:**
- Total dependency count
- Ecosystem detection
- Lock file freshness hints

## Presenting Results

Organize findings by severity. Lead with critical issues. For each finding, include:
- What the issue is
- Why it matters
- How to fix it

If no issues are found, confirm the dependency setup looks healthy.

## Script Reference

The `audit_deps.py` script accepts these arguments:

| Argument | Description |
|---|---|
| `path` | Project directory to scan (required) |
| `--json` | Output results as JSON |
| `--ecosystem` | Force ecosystem (node, python, go). Auto-detected by default. |

Exit codes: 0 = healthy, 1 = issues found, 2 = error.
