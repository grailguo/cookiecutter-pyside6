#!/usr/bin/env python3
"""
Script to synchronize version from VERSION.txt to pyproject.toml.

This script reads the version from VERSION.txt and updates the version
field in pyproject.toml to match. Run this script whenever you update
VERSION.txt to keep the package metadata in sync.
"""

import os
import re
import sys
from pathlib import Path


def sync_pyproject_version():
    """Sync version from VERSION.txt to pyproject.toml"""
    script_dir = Path(__file__).parent.parent
    version_file = script_dir / "VERSION.txt"
    pyproject_file = script_dir / "pyproject.toml"

    if not version_file.exists():
        print(f"ERROR: VERSION.txt not found: {version_file}")
        return False

    if not pyproject_file.exists():
        print(f"ERROR: pyproject.toml not found: {pyproject_file}")
        return False

    try:
        # Read version from VERSION.txt
        version = version_file.read_text(encoding="utf-8").strip()

        if not version:
            print("ERROR: VERSION.txt is empty")
            return False

        # Read pyproject.toml
        content = pyproject_file.read_text(encoding="utf-8")

        # Replace version line using simple pattern matching
        lines = content.splitlines()
        updated = False
        new_lines = []
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("version = "):
                # Replace the version value
                # Handle both single and double quotes
                new_line = re.sub(
                    r'version\s*=\s*["\'][^"\']*["\']',
                    f'version = "{version}"',
                    line,
                )
                new_lines.append(new_line)
                updated = True
            else:
                new_lines.append(line)

        if not updated:
            print("ERROR: Could not find version line in pyproject.toml")
            return False

        # Write updated content
        pyproject_file.write_text("\n".join(new_lines), encoding="utf-8")

        print(f"SUCCESS: Updated pyproject.toml version to {version}")
        return True

    except Exception as e:
        print(f"ERROR: Could not sync pyproject.toml version: {e}")
        return False


if __name__ == "__main__":
    success = sync_pyproject_version()
    sys.exit(0 if success else 1)