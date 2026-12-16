#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun bounty.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output).

Entry 9: winner of the 48-candidate pairwise tournament recorded
in CANDIDATES.md, where it beat entry 8 (the auto-reply lie) 2-1
across three judge personas. The mechanism changes on purpose:
entry 8 explained a text the caller already received. Entry 9
explains what the caller already heard: the pocket answered the
call and he listened to its owner lose an argument with a
self-checkout machine. 95 characters, inside the 1-120 gate. It
lost believability to entry 8 and won the laugh and sendability:
the caller's own three minutes become the shared joke, at no
cost to the caller.

Revision 2026-12-16: re-ran after the thinking_revised check
flag; output byte-identical (md5 14d2a3c7e778aa766665860a409d00e7),
ENTRY unchanged. See the post-run revision section in
CANDIDATES.md.
"""

import os
import sys

ENTRY = "Sorry, my pocket answered you at 9; you heard me lose an argument with a self-checkout machine."


def validate(entry: str) -> str:
    """Return an error message, or '' when the entry passes the gate."""
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    if not 1 <= len(entry) <= 120:
        return f"entry is {len(entry)} chars, need 1-120"
    if entry != entry.strip():
        return "entry must not have leading/trailing whitespace"
    return ""


def main() -> int:
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if not out_dir.strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2

    problem = validate(ENTRY)
    if problem:
        print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        print(
            f"FAIL: output_dir exists but is not a directory: {out_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
