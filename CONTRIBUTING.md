# Contributing

Contributions are welcome. Here is how to add a new example skill.

## Adding an Example Skill

1. Create a directory under `examples/` with a numbered prefix (e.g., `04-your-skill-name/`)
2. Follow the structure from one of the three tiers (see `templates/`)
3. Include a working `SKILL.md` with proper frontmatter
4. If your skill has scripts, test them with `--help` and `--json` flags
5. Verify no hardcoded paths, API keys, or personal data

## Pull Request Checklist

- [ ] Skill directory name matches `name` in SKILL.md frontmatter
- [ ] `description` field has specific trigger keywords
- [ ] Scripts use Python stdlib only (no external packages)
- [ ] Scripts have `--help` and `--json` support
- [ ] No secrets, API keys, or personal identifiers in any file
- [ ] README.md updated with the new example (if adding one)

## Reporting Issues

Open an issue if you find a bug in an example skill or have a suggestion for improvement.
