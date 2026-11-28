"""Extract CSS color tokens while ignoring comments and strings."""
from __future__ import annotations
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

COMMENT = re.compile(r"/\*.*?\*/", re.S)
STRING = re.compile(r"'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\"", re.S)
TOKEN = re.compile(r"(?P<hex>#[0-9a-fA-F]{3,8}\b)|(?P<func>\b(?:rgb|rgba|hsl|hsla)\s*\([^)]*\))", re.I)

def _mask(match: re.Match[str]) -> str:
    return "".join("\n" if ch == "\n" else " " for ch in match.group(0))

def inspect(text: str) -> dict[str, object]:
    visible = COMMENT.sub(_mask, text)
    visible = STRING.sub(_mask, visible)
    tokens = []
    for match in TOKEN.finditer(visible):
        line = visible.count("\n", 0, match.start()) + 1
        token = match.group(0)
        kind = "hex" if match.lastgroup == "hex" else token[:token.find("(")].strip().lower()
        tokens.append({"token": token, "kind": kind, "line": line, "column": match.start() - visible.rfind("\n", 0, match.start())})
    counts = Counter(item["token"] for item in tokens)
    return {"tokenCount": len(tokens), "uniqueCount": len(counts), "counts": dict(sorted(counts.items(), key=lambda item: item[0].casefold())), "occurrences": tokens}

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract CSS hex/rgb/hsl color tokens with line positions.")
    parser.add_argument("input", type=Path)
    args = parser.parse_args(argv)
    try: text = args.input.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 2
    print(json.dumps({"file": str(args.input), **inspect(text)}, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__": raise SystemExit(main())
