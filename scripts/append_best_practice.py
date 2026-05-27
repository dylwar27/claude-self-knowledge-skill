#!/usr/bin/env python3
"""Append a single best-practice entry to references/best_practices.md.

Keeps formatting consistent so the file stays scannable over time.

Usage:
    python append_best_practice.py \\
        --title "Bash sees outputs under /sessions/.../mnt/outputs" \\
        --context "Tried to ls /Users/... in bash and got No such file" \\
        --lesson "Translate host paths to /sessions/<id>/mnt/outputs/ before bash" \\
        --source "session abc123, user confirmed"

Or pipe a JSON object on stdin:
    echo '{"title":"...","context":"...","lesson":"...","source":"..."}' | \\
        python append_best_practice.py
"""

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
BEST_PRACTICES = SKILL_ROOT / "references" / "best_practices.md"


def build_entry(title: str, context: str, lesson: str, source: str) -> str:
    today = _dt.date.today().isoformat()
    return (
        f"\n## {today} — {title.strip()}\n"
        f"**Context:** {context.strip()}\n"
        f"**Lesson:** {lesson.strip()}\n"
        f"**Source:** {source.strip()}\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title")
    parser.add_argument("--context")
    parser.add_argument("--lesson")
    parser.add_argument("--source")
    parser.add_argument(
        "--file",
        default=str(BEST_PRACTICES),
        help="Override target file (default: references/best_practices.md)",
    )
    args = parser.parse_args()

    if not sys.stdin.isatty() and not args.title:
        data = json.loads(sys.stdin.read())
        title = data["title"]
        context = data["context"]
        lesson = data["lesson"]
        source = data["source"]
    else:
        missing = [
            f"--{name}"
            for name in ("title", "context", "lesson", "source")
            if getattr(args, name) is None
        ]
        if missing:
            parser.error(f"Missing required args: {', '.join(missing)}")
        title, context, lesson, source = (
            args.title,
            args.context,
            args.lesson,
            args.source,
        )

    entry = build_entry(title, context, lesson, source)
    target = Path(args.file)
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# Best Practices — Living Log\n", encoding="utf-8")

    with target.open("a", encoding="utf-8") as fp:
        fp.write(entry)

    print(f"Appended entry to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
