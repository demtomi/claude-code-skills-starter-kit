#!/bin/sh
# Install a skill from this repo into Claude Code
#
# Usage:
#   ./install.sh examples/01-commit-message-guide
#   ./install.sh examples/02-dependency-audit
#   ./install.sh examples/03-project-bootstrapper
#
# This copies the skill directory to ~/.claude/skills/
# To uninstall, delete the directory from ~/.claude/skills/

set -e

if [ -z "$1" ]; then
    echo "Usage: ./install.sh <skill-directory>"
    echo ""
    echo "Examples:"
    echo "  ./install.sh examples/01-commit-message-guide"
    echo "  ./install.sh examples/02-dependency-audit"
    echo "  ./install.sh examples/03-project-bootstrapper"
    exit 1
fi

SKILL_DIR="$1"
SKILL_NAME=$(basename "$SKILL_DIR")
TARGET_DIR="$HOME/.claude/skills/$SKILL_NAME"

if [ ! -f "$SKILL_DIR/SKILL.md" ]; then
    echo "Error: $SKILL_DIR/SKILL.md not found. Is this a valid skill directory?"
    exit 1
fi

if [ -d "$TARGET_DIR" ]; then
    echo "Skill '$SKILL_NAME' already exists at $TARGET_DIR"
    printf "Overwrite? [y/N] "
    read -r answer
    if [ "$answer" != "y" ] && [ "$answer" != "Y" ]; then
        echo "Aborted."
        exit 0
    fi
    rm -rf "$TARGET_DIR"
fi

mkdir -p "$HOME/.claude/skills"
cp -r "$SKILL_DIR" "$TARGET_DIR"

echo "Installed '$SKILL_NAME' to $TARGET_DIR"
echo "Restart Claude Code to pick up the new skill."
