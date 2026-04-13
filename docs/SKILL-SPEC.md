# SKILL.md Specification

The formal structure of a Claude Code skill file.

## Frontmatter (Required)

YAML block at the top of SKILL.md, enclosed in `---` delimiters.

```yaml
---
name: "skill-name"
description: "When and why to use this skill. Include trigger keywords."
metadata:
  version: 1.0.0
  author: "Author Name"
  category: "category-name"
---
```

### Fields

| Field | Required | Description |
|---|---|---|
| `name` | Yes | Skill identifier. Must match the directory name. Kebab-case. |
| `description` | Yes | Natural language description with trigger keywords. Claude uses this to decide when to activate the skill. |
| `metadata.version` | No | Semantic version (major.minor.patch) |
| `metadata.author` | No | Author name or organization |
| `metadata.category` | No | Grouping category (e.g., "developer-tools", "content", "security") |

### Description Best Practices

The description is the most important field. It determines when Claude activates your skill.

Good:
```yaml
description: "Audit project dependencies for common issues. Use when the user asks to check dependencies, audit packages, review outdated packages, or find dependency problems."
```

Bad:
```yaml
description: "A helpful tool for developers."
```

Include:
- What the skill does (first sentence)
- Trigger phrases ("Use when the user asks to...")
- Specific keywords the user would say

## Body Structure

After the frontmatter, the markdown body follows this recommended structure:

```markdown
# Skill Name

One-sentence summary.

## When to Use
Bullet list of activation triggers.

## How It Works
Step-by-step workflow. Reference scripts here.

## Script Reference (if scripts exist)
Table of arguments, flags, and exit codes.

## References (if references exist)
Pointers to files in the references/ directory.

## Examples
Input/output demonstrations.

## Rules
Constraints and edge case handling.
```

Not all sections are required. A basic skill needs only the title, When to Use, How It Works, and Examples.

## Scripts

### Location
All scripts go in `scripts/` inside the skill directory.

### Requirements
- Python 3.10+
- Standard library only (no external packages)
- Executable (`chmod +x`)
- Shebang line: `#!/usr/bin/env python3`

### CLI Pattern
Every script uses argparse:

```python
#!/usr/bin/env python3
"""Description of what this script does."""

import argparse
import json
import sys

def main():
    parser = argparse.ArgumentParser(description="...")
    parser.add_argument("input", help="...")
    parser.add_argument("--json", action="store_true",
                        dest="json_output", help="JSON output")
    args = parser.parse_args()

    # ... logic ...

    if args.json_output:
        print(json.dumps(result, indent=2))
    else:
        print(human_readable_output)

if __name__ == "__main__":
    main()
```

### Exit Codes

| Code | Meaning |
|---|---|
| 0 | Success / no issues |
| 1 | Issues found (for audit/check scripts) |
| 2 | Error (bad input, missing files) |

### Output Modes

Scripts support two output modes:

- **Human-readable** (default): Formatted text for display to the user
- **JSON** (`--json` flag): Structured data for programmatic use or piping

## References Directory

Additional markdown files in `references/` provide detailed documentation that would bloat SKILL.md if included inline.

Naming: use kebab-case filenames (e.g., `deprecated-packages.md`, `project-types.md`).

Reference SKILL.md to these files explicitly:
```markdown
See `references/deprecated-packages.md` for the full list.
```

## Expected Outputs Directory

Sample script outputs in `expected_outputs/` serve two purposes:

1. **Documentation**: Show users what the scripts produce
2. **Testing**: Verify modifications produce correct output

Use JSON format for expected outputs so they can be compared programmatically.

## Installation

Skills are installed by copying the skill directory to `~/.claude/skills/`:

```bash
cp -r my-skill ~/.claude/skills/my-skill
```

After installation, restart Claude Code to pick up the new skill.

## Validation Checklist

Before publishing a skill:

- [ ] `name` in frontmatter matches directory name
- [ ] `description` contains specific trigger keywords
- [ ] All scripts run without errors: `python3 scripts/main.py --help`
- [ ] Scripts use only Python stdlib (no pip dependencies)
- [ ] No hardcoded paths, API keys, or personal data
- [ ] SKILL.md is under 300 lines (move detail to references/)
- [ ] Examples show real input/output pairs
