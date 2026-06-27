#!/usr/bin/env python3
"""Check whether the repository accidentally expands beyond card-image workflow."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
CHECK_EXTS = {".md", ".py", ".txt", ".json", ".yml", ".yaml"}
ALLOWLIST = {"scripts/check_forbidden_scope.py"}

# Keep this repository narrow: no non-image content production modules.
FORBIDDEN_PATTERNS = [
    "爆款",
    "导语",
    "长篇",
    "运营日历",
    "发布话术生成",
    "选题库",
]


def main() -> int:
    problems = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in CHECK_EXTS:
            continue
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in FORBIDDEN_PATTERNS:
            if pattern in text and rel not in ALLOWLIST:
                problems.append((rel, pattern))

    if problems:
        print("Forbidden scope phrases found outside allowlist:")
        for rel, pattern in problems:
            print(f"- {rel}: {pattern}")
        return 1

    print("Passed: no non-image scope expansion detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
