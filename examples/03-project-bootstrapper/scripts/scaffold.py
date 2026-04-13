#!/usr/bin/env python3
"""Scaffold a new project with best-practice structure.

Generates directories, README, LICENSE, .gitignore, and CI config
based on the project type (python, node, go).

Usage:
    python3 scaffold.py my-project --type python
    python3 scaffold.py my-project --type node --license Apache-2.0
    python3 scaffold.py my-project --type go --dry-run
    python3 scaffold.py my-project --type python --json
"""

import argparse
import datetime
import json
import os
import subprocess
import sys
from pathlib import Path


# Project structures by type
STRUCTURES = {
    "python": {
        "dirs": [
            "src/{{project_name_snake}}",
            "tests",
            "docs",
        ],
        "files": {
            "src/{{project_name_snake}}/__init__.py": '"""{{description}}"""\n\n__version__ = "0.1.0"\n',
            "src/{{project_name_snake}}/main.py": '"""Main entry point."""\n\n\ndef main():\n    print("Hello from {{project_name}}")\n\n\nif __name__ == "__main__":\n    main()\n',
            "tests/__init__.py": "",
            "tests/test_main.py": '"""Tests for main module."""\n\nfrom {{project_name_snake}}.main import main\n\n\ndef test_main(capsys):\n    main()\n    captured = capsys.readouterr()\n    assert "Hello from {{project_name}}" in captured.out\n',
            "pyproject.toml": '[project]\nname = "{{project_name}}"\nversion = "0.1.0"\ndescription = "{{description}}"\nrequires-python = ">=3.10"\n\n[project.scripts]\n{{project_name_snake}} = "{{project_name_snake}}.main:main"\n\n[tool.pytest.ini_options]\ntestpaths = ["tests"]\n',
            ".gitignore": "__pycache__/\n*.py[cod]\n*.egg-info/\ndist/\nbuild/\n.venv/\n.env\n.mypy_cache/\n.pytest_cache/\n",
            ".env.example": "# Add your environment variables here\n# EXAMPLE_API_KEY=your-key-here\n",
        },
    },
    "node": {
        "dirs": [
            "src",
            "tests",
            "docs",
        ],
        "files": {
            "src/index.ts": '/**\n * {{description}}\n */\n\nexport function main(): void {\n  console.log("Hello from {{project_name}}");\n}\n\nmain();\n',
            "tests/index.test.ts": 'import { describe, it, expect } from "vitest";\n\ndescribe("{{project_name}}", () => {\n  it("should work", () => {\n    expect(true).toBe(true);\n  });\n});\n',
            "package.json": '{{\n  "name": "{{project_name}}",\n  "version": "0.1.0",\n  "description": "{{description}}",\n  "type": "module",\n  "main": "dist/index.js",\n  "scripts": {{\n    "build": "tsc",\n    "test": "vitest run",\n    "dev": "tsx src/index.ts"\n  }}\n}}\n',
            "tsconfig.json": '{{\n  "compilerOptions": {{\n    "target": "ES2022",\n    "module": "ESNext",\n    "moduleResolution": "bundler",\n    "outDir": "dist",\n    "rootDir": "src",\n    "strict": true,\n    "esModuleInterop": true,\n    "skipLibCheck": true\n  }},\n  "include": ["src"]\n}}\n',
            ".gitignore": "node_modules/\ndist/\n.env\n*.log\n.DS_Store\n",
            ".env.example": "# Add your environment variables here\n# EXAMPLE_API_KEY=your-key-here\n",
        },
    },
    "go": {
        "dirs": [
            "cmd/{{project_name_snake}}",
            "internal",
            "docs",
        ],
        "files": {
            "cmd/{{project_name_snake}}/main.go": 'package main\n\nimport "fmt"\n\nfunc main() {{\n\tfmt.Println("Hello from {{project_name}}")\n}}\n',
            "internal/.gitkeep": "",
            "go.mod": "module github.com/youruser/{{project_name}}\n\ngo 1.21\n",
            ".gitignore": "bin/\n*.exe\n.env\n",
            ".env.example": "# Add your environment variables here\n# EXAMPLE_API_KEY=your-key-here\n",
        },
    },
}

README_TEMPLATE = """# {{project_name}}

{{description}}

## Getting Started

### Prerequisites

{{prerequisites}}

### Installation

{{installation}}

### Usage

{{usage}}

## Development

{{development}}

## License

{{license_line}}
"""

PREREQUISITES = {
    "python": "- Python 3.10+",
    "node": "- Node.js 18+\n- npm or pnpm",
    "go": "- Go 1.21+",
}

INSTALLATION = {
    "python": "```bash\ngit clone https://github.com/youruser/{{project_name}}.git\ncd {{project_name}}\npython -m venv .venv\nsource .venv/bin/activate\npip install -e .\n```",
    "node": "```bash\ngit clone https://github.com/youruser/{{project_name}}.git\ncd {{project_name}}\nnpm install\n```",
    "go": "```bash\ngit clone https://github.com/youruser/{{project_name}}.git\ncd {{project_name}}\ngo build ./cmd/{{project_name_snake}}\n```",
}

USAGE = {
    "python": "```bash\npython -m {{project_name_snake}}.main\n```",
    "node": "```bash\nnpm run dev\n```",
    "go": "```bash\ngo run ./cmd/{{project_name_snake}}\n```",
}

DEVELOPMENT = {
    "python": "```bash\npytest\n```",
    "node": "```bash\nnpm test\n```",
    "go": "```bash\ngo test ./...\n```",
}

MIT_LICENSE = """MIT License

Copyright (c) {{year}} {{author}}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

APACHE_LICENSE_HEADER = """Copyright {{year}} {{author}}

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
"""


def render(template: str, variables: dict) -> str:
    """Simple template rendering - replace {{key}} with values."""
    import re

    def replacer(match):
        key = match.group(1).strip()
        if key in variables:
            return str(variables[key])
        return match.group(0)

    return re.sub(r"\{\{(\s*\w+\s*)\}\}", replacer, template)


def get_git_author() -> str:
    """Get author name from git config."""
    try:
        result = subprocess.run(
            ["git", "config", "user.name"],
            capture_output=True, text=True, timeout=5
        )
        if result.returncode == 0 and result.stdout.strip():
            return result.stdout.strip()
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    return "Your Name"


def build_plan(name: str, project_type: str, description: str, license_type: str, output_dir: str) -> dict:
    """Build the scaffold plan without creating files."""
    structure = STRUCTURES[project_type]
    variables = {
        "project_name": name,
        "project_name_snake": name.replace("-", "_"),
        "project_name_pascal": "".join(w.capitalize() for w in name.split("-")),
        "description": description,
        "year": str(datetime.datetime.now().year),
        "author": get_git_author(),
        "prerequisites": PREREQUISITES[project_type],
        "installation": render(INSTALLATION[project_type], {"project_name": name, "project_name_snake": name.replace("-", "_")}),
        "usage": render(USAGE[project_type], {"project_name": name, "project_name_snake": name.replace("-", "_")}),
        "development": DEVELOPMENT[project_type],
        "license_line": f"This project is licensed under the {license_type} License - see the LICENSE file for details." if license_type != "none" else "",
    }

    plan = {
        "project_name": name,
        "project_type": project_type,
        "output_dir": str(Path(output_dir) / name),
        "directories": [],
        "files": [],
    }

    # Directories
    for d in structure["dirs"]:
        plan["directories"].append(render(d, variables))

    # Files from structure
    for filepath, content in structure["files"].items():
        rendered_path = render(filepath, variables)
        rendered_content = render(content, variables)
        plan["files"].append({"path": rendered_path, "size": len(rendered_content)})

    # README
    readme_content = render(README_TEMPLATE, variables)
    plan["files"].append({"path": "README.md", "size": len(readme_content)})

    # LICENSE
    if license_type == "MIT":
        plan["files"].append({"path": "LICENSE", "size": len(MIT_LICENSE)})
    elif license_type == "Apache-2.0":
        plan["files"].append({"path": "LICENSE", "size": len(APACHE_LICENSE_HEADER)})

    return plan, variables


def create_project(plan: dict, variables: dict, structures: dict, project_type: str, license_type: str):
    """Create the project files and directories."""
    base = Path(plan["output_dir"])

    if base.exists():
        print(f"Error: Directory '{base}' already exists", file=sys.stderr)
        sys.exit(1)

    base.mkdir(parents=True)

    # Create directories
    for d in plan["directories"]:
        (base / d).mkdir(parents=True, exist_ok=True)

    # Create files
    structure = structures[project_type]
    for filepath, content in structure["files"].items():
        rendered_path = render(filepath, variables)
        rendered_content = render(content, variables)
        file_path = base / rendered_path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(rendered_content)

    # README
    readme = render(README_TEMPLATE, variables)
    (base / "README.md").write_text(readme)

    # LICENSE
    if license_type == "MIT":
        (base / "LICENSE").write_text(render(MIT_LICENSE, variables))
    elif license_type == "Apache-2.0":
        (base / "LICENSE").write_text(render(APACHE_LICENSE_HEADER, variables))


def main():
    parser = argparse.ArgumentParser(
        description="Scaffold a new project with best-practice structure"
    )
    parser.add_argument("name", help="Project name (kebab-case)")
    parser.add_argument("--type", required=True, choices=["python", "node", "go"], dest="project_type", help="Project type")
    parser.add_argument("--description", default="A new project", help="Project description")
    parser.add_argument("--license", default="MIT", choices=["MIT", "Apache-2.0", "none"], dest="license_type", help="License type")
    parser.add_argument("--output", default=".", help="Output directory (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="Preview structure without creating files")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Output plan as JSON")

    args = parser.parse_args()

    # Validate name
    if not all(c.isalnum() or c == "-" for c in args.name):
        print("Error: Project name should be kebab-case (letters, numbers, hyphens)", file=sys.stderr)
        sys.exit(1)

    plan, variables = build_plan(
        args.name, args.project_type, args.description,
        args.license_type, args.output
    )

    if args.json_output:
        print(json.dumps(plan, indent=2))
        return

    if args.dry_run:
        print(f"Project: {plan['project_name']} ({args.project_type})")
        print(f"Location: {plan['output_dir']}")
        print()
        print("Directories:")
        for d in plan["directories"]:
            print(f"  {d}/")
        print()
        print("Files:")
        for f in plan["files"]:
            print(f"  {f['path']}")
        return

    create_project(plan, variables, STRUCTURES, args.project_type, args.license_type)
    print(f"Created project '{args.name}' at {plan['output_dir']}")
    print()
    print("Next steps:")
    print(f"  cd {args.name}")
    print(f"  git init")
    if args.project_type == "python":
        print("  python -m venv .venv && source .venv/bin/activate")
        print("  pip install -e .")
    elif args.project_type == "node":
        print("  npm install")
    elif args.project_type == "go":
        print("  go mod tidy")


if __name__ == "__main__":
    main()
