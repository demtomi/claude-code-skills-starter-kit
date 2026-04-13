---
name: "project-bootstrapper"
description: "Scaffold new projects with best-practice structure. Use when the user asks to start a new project, bootstrap a project, scaffold a repo, or create project boilerplate."
metadata:
  version: 1.0.0
  author: "Your Name"
  category: "developer-tools"
---

# Project Bootstrapper

Scaffold new projects with a consistent, professional structure. Generates README, LICENSE, .gitignore, CI config, and directory layout based on the project type.

## When to Use

- User wants to start a new project from scratch
- User asks to scaffold, bootstrap, or create boilerplate
- User needs a project structure recommendation

## Supported Project Types

- **python** - Python package/application with pyproject.toml, src layout, pytest
- **node** - Node.js/TypeScript project with package.json, src, tests
- **go** - Go module with cmd/internal layout

See `references/project-types.md` for the full structure of each type.

## How It Works

### Step 1: Determine project type and details

Ask the user for:
- Project name (kebab-case, e.g., `my-cool-project`)
- Project type (python, node, go)
- Description (one sentence)
- License preference (MIT, Apache-2.0, or none)

### Step 2: Generate the scaffold

Run the scaffold script:
```
python3 scripts/scaffold.py <project-name> --type <python|node|go> --description "Project description" --license MIT
```

For a dry run (preview without creating files):
```
python3 scripts/scaffold.py <project-name> --type python --dry-run
```

For JSON output:
```
python3 scripts/scaffold.py <project-name> --type python --json
```

### Step 3: Review and customize

Present the generated structure to the user. Highlight files they should edit first:
1. README.md - Update description and usage
2. .env.example - Add any environment variables needed
3. The main source file - Start writing code

## Template System

The `template_renderer.py` script handles variable substitution in templates. It replaces placeholders like `{{project_name}}`, `{{description}}`, and `{{year}}` with actual values.

Supported variables:
- `{{project_name}}` - Project name in kebab-case
- `{{project_name_snake}}` - Project name in snake_case
- `{{project_name_pascal}}` - Project name in PascalCase
- `{{description}}` - Project description
- `{{year}}` - Current year
- `{{author}}` - Author name (from git config or "Your Name")

## Script Reference

### scaffold.py

| Argument | Description |
|---|---|
| `name` | Project name in kebab-case (required) |
| `--type` | Project type: python, node, go (required) |
| `--description` | Project description (default: "A new project") |
| `--license` | License type: MIT, Apache-2.0, none (default: MIT) |
| `--output` | Output directory (default: current directory) |
| `--dry-run` | Preview structure without creating files |
| `--json` | Output plan as JSON |

### template_renderer.py

| Argument | Description |
|---|---|
| `template` | Template string or file path |
| `--vars` | JSON string of variables to substitute |
| `--file` | Read template from file instead of argument |

Exit codes: 0 = success, 1 = error.
