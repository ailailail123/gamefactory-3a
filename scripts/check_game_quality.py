#!/usr/bin/env python3
"""Game Quality Gate (AAA feel) — structural design review.

Verifies that the repo keeps the quality bar defined in
docs/AAA_QUALITY_STANDARDS.md:
  1. The game-feel skill pack exists and is non-empty.
  2. Every operator with Python code ships documentation (spec/guard).
  3. The AAA quality standards doc is present in docs/.

Exit code 0 = pass, 1 = fail. Intended to be wired into CI
(.github/workflows/game-quality.yml) and to be runnable locally:

    python scripts/check_game_quality.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

CHECKS = []


def check(name):
    def deco(fn):
        CHECKS.append((name, fn))
        return fn
    return deco


@check("game-feel skill pack present")
def check_game_feel():
    skill = ROOT / "agent_skills" / "game-feel" / "SKILL.md"
    if not skill.is_file() or skill.stat().st_size == 0:
        return False, f"missing or empty: {skill.relative_to(ROOT)}"
    return True, "game-feel SKILL.md present"


@check("operators documented")
def check_operators():
    missing = []
    for op_dir in (ROOT / "operators").iterdir():
        if not op_dir.is_dir() or op_dir.name.startswith("_"):
            continue
        has_py = any(op_dir.rglob("*.py"))
        has_docs = any(op_dir.rglob("*.md"))
        if has_py and not has_docs:
            missing.append(op_dir.name)
    if missing:
        return False, "operators missing docs: " + ", ".join(missing)
    return True, "all operators documented"


@check("AAA quality standards doc present")
def check_standards_doc():
    doc = ROOT / "docs" / "AAA_QUALITY_STANDARDS.md"
    if not doc.is_file():
        return False, "missing docs/AAA_QUALITY_STANDARDS.md"
    return True, "docs/AAA_QUALITY_STANDARDS.md present"


def main() -> int:
    failed = False
    for name, fn in CHECKS:
        ok, msg = fn()
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {msg}")
        failed = failed or not ok
    if failed:
        print("\nGame quality gate: FAILED")
        return 1
    print("\nGame quality gate: PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
