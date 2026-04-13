#!/usr/bin/env python3
"""Render templates with variable substitution.

Replaces {{variable_name}} placeholders with provided values.

Usage:
    python3 template_renderer.py "Hello {{name}}" --vars '{"name": "World"}'
    python3 template_renderer.py --file template.md --vars '{"project_name": "my-app"}'
"""

import argparse
import json
import re
import sys


def render(template: str, variables: dict) -> str:
    """Replace {{key}} placeholders with values from variables dict."""
    def replacer(match):
        key = match.group(1).strip()
        if key in variables:
            return str(variables[key])
        return match.group(0)  # Leave unmatched placeholders as-is

    return re.sub(r"\{\{(\s*\w+\s*)\}\}", replacer, template)


def to_snake_case(name: str) -> str:
    """Convert kebab-case to snake_case."""
    return name.replace("-", "_")


def to_pascal_case(name: str) -> str:
    """Convert kebab-case to PascalCase."""
    return "".join(word.capitalize() for word in name.split("-"))


def build_variables(base_vars: dict) -> dict:
    """Expand base variables with derived forms."""
    expanded = dict(base_vars)
    if "project_name" in expanded:
        name = expanded["project_name"]
        expanded.setdefault("project_name_snake", to_snake_case(name))
        expanded.setdefault("project_name_pascal", to_pascal_case(name))
    return expanded


def main():
    parser = argparse.ArgumentParser(
        description="Render templates with variable substitution"
    )
    parser.add_argument("template", nargs="?", help="Template string")
    parser.add_argument("--file", help="Read template from file")
    parser.add_argument("--vars", required=True, help="JSON string of variables")

    args = parser.parse_args()

    if args.file:
        try:
            with open(args.file) as f:
                template = f.read()
        except FileNotFoundError:
            print(f"Error: Template file '{args.file}' not found", file=sys.stderr)
            sys.exit(1)
    elif args.template:
        template = args.template
    else:
        print("Error: Provide a template string or --file", file=sys.stderr)
        sys.exit(1)

    try:
        variables = json.loads(args.vars)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in --vars: {e}", file=sys.stderr)
        sys.exit(1)

    variables = build_variables(variables)
    result = render(template, variables)
    print(result)


if __name__ == "__main__":
    main()
