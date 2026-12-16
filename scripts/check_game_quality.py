#!/usr/bin/env python3
"""Game Quality Gate (AAA feel) — structural design review.

Verifies that the repo keeps the quality bar defined in
docs/AAA_QUALITY_STANDARDS.md:
  1. The game-feel skill pack exists and is non-empty.
  2. Operators follow the repo's documented uniform layout
     (operator.py + funcs/ + metrics/, documented centrally in
     operators/README.md) and every operator exposes a metrics dir.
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


@check("operators follow uniform layout")
def check_operators():
    operators_readme = ROOT / "operators" / "README.md"
    if not operators_readme.is_file():
        return False, "missing operators/README.md (central operator docs)"
    missing = []
    for op_dir in (ROOT / "operators").iterdir():
        if not op_dir.is_dir() or op_dir.name.startswith("_"):
            continue
        has_operator_py = (op_dir / "operator.py").is_file()
        if has_operator_py:
            has_metrics = (op_dir / "metrics").is_dir()
            has_funcs = (op_dir / "funcs").is_dir()
            if not (has_metrics and has_funcs):
                missing.append(f"{op_dir.name} (funcs={has_funcs}, metrics={has_metrics})")
    if missing:
        return False, "operators missing funcs/metrics: " + "; ".join(missing)
    return True, "all operators follow operator.py + funcs/ + metrics/ layout"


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
