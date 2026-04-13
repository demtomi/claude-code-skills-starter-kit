---
name: "commit-message-guide"
description: "Guide Claude to write conventional commit messages by analyzing staged git diffs. Use when the user asks to commit, write a commit message, or says 'commit this'."
metadata:
  version: 1.0.0
  author: "Your Name"
  category: "developer-tools"
---

# Commit Message Guide

Write clear, conventional commit messages by analyzing what changed in the staged diff.

## When to Use

- User asks you to commit changes
- User asks for a commit message
- User says "commit this" or "write a commit message"

## Commit Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Type (required)

Use one of these types based on the nature of the change:

- **feat**: A new feature or capability
- **fix**: A bug fix
- **docs**: Documentation changes only
- **style**: Formatting, missing semicolons, whitespace (no logic change)
- **refactor**: Code restructuring without changing external behavior
- **perf**: Performance improvement
- **test**: Adding or updating tests
- **build**: Build system or dependency changes
- **ci**: CI/CD configuration changes
- **chore**: Maintenance tasks (updating .gitignore, configs)

### Scope (optional)

The module, component, or area affected. Examples: `auth`, `api`, `ui`, `db`, `config`.

### Subject (required)

- Imperative mood: "add feature" not "added feature"
- Lowercase first letter
- No period at the end
- Under 50 characters

### Body (when needed)

Add a body when the subject alone does not explain why the change was made.

- Wrap at 72 characters
- Explain what and why, not how
- Separate from subject with a blank line

### Footer (when needed)

- Breaking changes: `BREAKING CHANGE: <description>`
- Issue references: `Closes #123` or `Fixes #456`

## Process

1. Run `git diff --staged` to see what is being committed
2. Identify the primary type of change
3. Determine the scope from the files changed
4. Write the subject in imperative mood
5. Add a body if the change is not self-explanatory
6. Add footer for breaking changes or issue references

## Examples

Single file, simple change:
```
fix(auth): handle expired token redirect
```

Multiple files, needs explanation:
```
refactor(api): extract validation into middleware

Validation logic was duplicated across 5 route handlers.
Moving it to middleware reduces code and ensures consistent
error responses across all endpoints.
```

Breaking change:
```
feat(api): require authentication on /users endpoint

BREAKING CHANGE: GET /users now requires a valid Bearer token.
Unauthenticated requests return 401 instead of the user list.
```

## Rules

- One commit per logical change. Do not bundle unrelated changes.
- If staged changes span multiple concerns, suggest splitting into separate commits.
- When unsure about type, prefer `fix` for corrections and `feat` for additions.
- Do not add scope if the change touches many unrelated areas.
