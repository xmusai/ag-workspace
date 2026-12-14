#!/usr/bin/env python3
"""Show what a team member changed between Claude's draft and the signed-off credit report.

Usage:  python3 review_diff.py <case folder>

Compares <case folder>/report.draft.json (Claude's draft, never edited) with
<case folder>/report.json (the version after the team member's changes) and prints
every changed field as a Markdown list, ready to paste into the Review section of case.md.
The draft label is ignored. Needs only the Python standard library.
"""
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):  # Windows consoles default to a legacy code page
    sys.stdout.reconfigure(encoding="utf-8")

IGNORED = {"label", "demo"}


def flatten(value, prefix=""):
    """Turn nested JSON into {"company › VAT number › status": value}."""
    out = {}
    if isinstance(value, dict):
        for key, item in value.items():
            if not prefix and key in IGNORED:
                continue
            out.update(flatten(item, f"{prefix} › {key}" if prefix else key))
    elif isinstance(value, list):
        for i, item in enumerate(value):
            label = item.get("Year", i + 1) if isinstance(item, dict) else i + 1
            out.update(flatten(item, f"{prefix} › {label}"))
    else:
        out[prefix] = value
    return out


def show(value):
    text = json.dumps(value, ensure_ascii=False) if not isinstance(value, str) else value
    return f"“{text}”" if len(text) <= 200 else f"“{text[:200]}…” ({len(text)} characters)"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    case = Path(sys.argv[1])
    draft_path, final_path = case / "report.draft.json", case / "report.json"
    for path in (draft_path, final_path):
        if not path.exists():
            print(f"Missing {path}")
            return 2
    draft = flatten(json.loads(draft_path.read_text(encoding="utf-8")))
    final = flatten(json.loads(final_path.read_text(encoding="utf-8")))

    changes = []
    for key in sorted(set(draft) | set(final), key=lambda k: (k.split(" › ")[0], k)):
        before, after = draft.get(key), final.get(key)
        if before == after:
            continue
        if key not in final:
            changes.append(f"- **{key}** removed (was {show(before)})")
        elif key not in draft:
            changes.append(f"- **{key}** added: {show(after)}")
        else:
            changes.append(f"- **{key}**: {show(before)} → {show(after)}")

    print("\n".join(changes) if changes else "No changes: sent as drafted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
