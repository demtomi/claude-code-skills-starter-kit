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

### Step 2: Run the primary script

```
python3 scripts/main.py <command> <args> [--options]
```

### Step 3: Run supporting scripts (if needed)

```
python3 scripts/helper.py <args>
```

### Step 4: Present results

Describe output formatting.

## Script Reference

### main.py

| Argument | Description |
|---|---|
| `command` | Subcommand to run |
| `--json` | Output as JSON |

### helper.py

| Argument | Description |
|---|---|
| `input` | Input to process |

Exit codes: 0 = success, 1 = issues found, 2 = error.

## References

See `references/` for:
- Topic 1 - `references/topic1.md`
- Topic 2 - `references/topic2.md`

## Expected Outputs

See `expected_outputs/` for sample script outputs. Use these to verify your modifications produce correct results.

## Rules

- Rule 1
- Rule 2
