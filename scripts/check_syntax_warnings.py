#!/usr/bin/env python3
"""Fail if any Python file in the repo produces SyntaxWarnings (e.g. invalid escape sequences).

Used by .github/workflows/ci.yml to keep the codebase warning-free.
"""
import pathlib
import subprocess
import sys

EXCLUDE = ("__pycache__", "third_party")


def main() -> int:
    bad = []
    for py in pathlib.Path(".").rglob("*.py"):
        if any(part in str(py) for part in EXCLUDE):
            continue
        result = subprocess.run(
            [
                sys.executable,
                "-W",
                "error::SyntaxWarning",
                "-c",
                f'compile(open({str(py)!r}, encoding="utf-8").read(), {str(py)!r}, "exec")',
            ],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            bad.append((str(py), result.stderr.strip().splitlines()[-1] if result.stderr.strip() else ""))

    if bad:
        print("Files with SyntaxWarnings:")
        for path, err in bad:
            print(f"  {path}: {err}")
        return 1
    print("No SyntaxWarnings found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
