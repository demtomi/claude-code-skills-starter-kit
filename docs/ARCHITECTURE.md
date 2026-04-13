# How Claude Code Skills Work

Skills extend Claude Code with domain-specific knowledge and tools. When you install a skill, Claude gains new capabilities it can apply during your conversations.

## The Matching Flow

```
User prompt
    |
    v
Claude reads skill descriptions (from SKILL.md frontmatter)
    |
    v
Matches relevant skills based on keywords in the description field
    |
    v
Loads the full SKILL.md content into context
    |
    v
Claude follows the skill's instructions, runs scripts if needed
    |
    v
Presents results to the user
```

## What Gets Loaded

When Claude matches a skill, it loads:

1. **SKILL.md** - The full markdown content becomes part of Claude's context. This is where you put instructions, workflows, and rules.
2. **scripts/** - Python scripts that Claude can execute using the Bash tool. These do the heavy lifting (parsing files, generating output, running checks).
3. **references/** - Additional markdown files that SKILL.md can reference. Claude reads these when the skill instructions say to.

## Why Skills Work

Skills are effective because they solve two problems:

**Problem 1: Claude forgets between conversations.**
Without skills, you re-explain your commit message format, your testing conventions, or your project structure every session. A skill persists this knowledge.

**Problem 2: Claude lacks specialized tools.**
Python scripts give Claude the ability to parse files, run checks, and generate structured output. Without scripts, Claude has to do everything through conversation.

## Skill Directory Structure

```
skill-name/
  SKILL.md              Required. Instructions and metadata.
  scripts/              Optional. Python tools Claude can run.
    tool.py
  references/           Optional. Supporting docs for deep dives.
    guide.md
  expected_outputs/     Optional. Sample outputs for testing.
    sample.json
```

## The Three Tiers

| Tier | Contents | When to use |
|---|---|---|
| Basic | SKILL.md only | Guidance and workflow skills (commit messages, code review checklists) |
| Standard | SKILL.md + script + references | Skills that need to parse or analyze files |
| Advanced | SKILL.md + multiple scripts + references + expected_outputs | Full toolkits with multi-step workflows |

Start with Basic. Add scripts only when markdown instructions alone are not enough.

## Script Conventions

All scripts follow the same pattern:

- **Python 3.10+**, stdlib only (no pip install)
- **argparse** for CLI arguments
- **Dual output**: human-readable by default, JSON with `--json` flag
- **Exit codes**: 0 = success, 1 = issues found, 2 = error
- **No side effects** unless the skill explicitly creates files (like a scaffolder)

This consistency matters. Claude knows how to call any skill's scripts because they all work the same way.

## Trigger Keywords

The `description` field in SKILL.md frontmatter is how Claude decides to activate a skill. Write it as a natural language sentence with the keywords a user would say:

```yaml
description: "Audit project dependencies for common issues. Use when the user asks to check dependencies, audit packages, or find dependency problems."
```

Be specific. Vague descriptions lead to false activations.

## Context Size

Everything in SKILL.md gets loaded into Claude's context window. This means:

- Keep SKILL.md focused. 80-300 lines is the sweet spot.
- Put detailed reference material in `references/` files, not inline.
- Long skills eat into the context available for your conversation.

A 100-line skill costs roughly 500 tokens of context. A 1,000-line skill costs 5,000 tokens. The tradeoff is always: more skill detail vs. more room for conversation.
