---
name: "your-skill-name"
description: "Describe when this skill should activate. Use when the user asks to..."
metadata:
  version: 1.0.0
  author: "Your Name"
  category: "your-category"
---

# Your Skill Name

One-sentence description of what this skill does.

## When to Use

- Trigger condition 1
- Trigger condition 2
- Trigger condition 3

## How It Works

### Step 1: Gather context

What information does Claude need?

### Step 2: Run the script

```
python3 scripts/main.py <required-arg> [--optional-flag]
```

For JSON output:
```
python3 scripts/main.py <required-arg> --json
```

### Step 3: Present results

Describe how to format and present the script output.

## Script Reference

| Argument | Description |
|---|---|
| `input` | Required input (positional) |
| `--json` | Output as JSON |
| `--verbose` | Show detailed output |

Exit codes: 0 = success, 1 = issues found, 2 = error.

## References

See `references/` for additional documentation on:
- Topic 1
- Topic 2

## Rules

- Rule 1
- Rule 2
