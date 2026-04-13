# Claude Code Skills Starter Kit

Build custom skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Three working examples, copy-paste templates, and a complete spec.

Skills extend Claude Code with domain-specific knowledge and tools. Install a skill, and Claude gains new capabilities it can use during your conversations.

## Quick Start

1. Clone this repo:
```bash
git clone https://github.com/demtomi/claude-code-skills-starter-kit.git
cd claude-code-skills-starter-kit
```

2. Install an example skill:
```bash
./install.sh examples/01-commit-message-guide
```

3. Restart Claude Code. The skill is now active.

## How Skills Work

```
User says "commit this"
       |
       v
Claude matches "commit" to the commit-message-guide skill
       |
       v
SKILL.md loads into context (instructions, rules, examples)
       |
       v
Claude follows the skill: reads the diff, writes a conventional commit message
```

A skill is a directory with a `SKILL.md` file. That file contains frontmatter (metadata) and markdown (instructions). Claude reads it and follows it. Optionally, skills include Python scripts for analysis and file processing.

## Skill Anatomy

Every skill starts with a `SKILL.md` file:

```yaml
---
name: "commit-message-guide"
description: "Guide Claude to write conventional commit messages. Use when the user asks to commit or write a commit message."
metadata:
  version: 1.0.0
  author: "Your Name"
---

# Commit Message Guide

Write conventional commit messages from staged diffs.

## When to Use
- User asks to commit changes
- User says "commit this"

## How It Works
1. Read the staged diff
2. Determine the change type (feat, fix, refactor...)
3. Write the message in conventional format

## Examples
...
```

The `description` field is the trigger. Claude reads all skill descriptions and activates the ones that match what you asked for. Write it with specific keywords.

## Three Tiers

| Tier | Contents | Example | Best for |
|---|---|---|---|
| **Basic** | SKILL.md only | `01-commit-message-guide` | Guidance, checklists, formatting rules |
| **Standard** | SKILL.md + script + references | `02-dependency-audit` | File parsing, analysis, checks |
| **Advanced** | SKILL.md + multiple scripts + refs + expected outputs | `03-project-bootstrapper` | Multi-step workflows, code generation |

## Example Skills

### 01 - Commit Message Guide (Basic)

Pure markdown skill. Teaches Claude to write conventional commit messages (`feat`, `fix`, `refactor`...) by analyzing staged git diffs.

**What it teaches:** Frontmatter format, trigger keywords, structured instructions with no code.

### 02 - Dependency Audit (Standard)

Scans `package.json`, `requirements.txt`, or `go.mod` for missing lock files, wildcard versions, and deprecated packages.

```bash
# Try it
python3 examples/02-dependency-audit/scripts/audit_deps.py /path/to/project
python3 examples/02-dependency-audit/scripts/audit_deps.py /path/to/project --json
```

**What it teaches:** Python scripts with argparse, dual output (human + JSON), references directory.

### 03 - Project Bootstrapper (Advanced)

Scaffolds new projects with README, LICENSE, .gitignore, and directory structure for Python, Node.js, or Go.

```bash
# Try it
python3 examples/03-project-bootstrapper/scripts/scaffold.py my-app --type python --dry-run
python3 examples/03-project-bootstrapper/scripts/scaffold.py my-app --type node --json
```

**What it teaches:** Multi-script coordination, template rendering, expected outputs for testing.

## Build Your Own

1. Copy a template:
```bash
cp -r templates/basic my-new-skill
# or templates/standard for skills with scripts
# or templates/advanced for multi-script skills
```

2. Edit `SKILL.md`:
   - Set the `name` to match your directory name
   - Write a specific `description` with trigger keywords
   - Fill in the workflow steps and examples

3. (Standard/Advanced) Edit `scripts/main.py`:
   - Implement your analysis logic in the `analyze()` function
   - Keep using stdlib only (no pip install)
   - Maintain the argparse + dual output pattern

4. Install and test:
```bash
./install.sh my-new-skill
# Restart Claude Code, then try triggering your skill
```

## Python Script Conventions

All scripts in this repo follow the same pattern:

- **Python 3.10+**, standard library only
- **argparse** for CLI (every script has `--help`)
- **Dual output**: human-readable by default, `--json` for structured data
- **Exit codes**: 0 success, 1 issues found, 2 error
- **No side effects** unless explicitly creating files

This consistency matters. Claude knows how to call any script because they all work the same way.

## Installation

Copy a skill directory to `~/.claude/skills/`:

```bash
# Using the install script
./install.sh examples/02-dependency-audit

# Or manually
cp -r examples/02-dependency-audit ~/.claude/skills/dependency-audit
```

Restart Claude Code after installing. Skills are picked up on startup.

To uninstall, delete the directory from `~/.claude/skills/`.

## Testing Your Skill

1. **Script tests** - Run each script with `--help` to verify it parses:
```bash
python3 scripts/main.py --help
```

2. **Manual test** - Install the skill and try triggering it in a Claude Code conversation. Use the exact phrases from your `description` field.

3. **Expected outputs** - If you have an `expected_outputs/` directory, compare script output against the samples.

## Documentation

- [Architecture](docs/ARCHITECTURE.md) - How skills work internally
- [SKILL.md Specification](docs/SKILL-SPEC.md) - Formal format reference

## FAQ

**Can I use npm/pip packages in scripts?**
No. Scripts must use Python standard library only. Claude Code runs scripts directly without a package manager.

**Can scripts make network requests?**
Technically yes (via `urllib`), but avoid it. Skills should work offline. If you need API calls, have Claude make them through its own tools instead.

**How big should SKILL.md be?**
80-300 lines is the sweet spot. Everything in SKILL.md gets loaded into Claude's context window. Long skills eat into conversation space. Move detailed reference material to `references/` files.

**Can I use JavaScript/TypeScript for scripts?**
Python is the convention. Claude knows the argparse pattern and can call Python scripts reliably. Using a different language works but breaks the consistency that makes skills predictable.

**How does Claude know which skill to activate?**
It reads all `description` fields from installed skills and matches them against your prompt. Specific keywords in the description field drive activation.

**Can I have multiple skills active at once?**
Yes. Claude can match and load multiple skills in a single conversation if the prompt triggers them.

## License

MIT

---

Built by [Tamas Demeter](https://tamasdemeter.com) / DTS Consulting
