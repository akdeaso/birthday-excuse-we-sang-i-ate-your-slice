"""Entry for 'The Funniest One-Line Excuse for Forgetting a Birthday'.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt, per the bounty rules). Standard library only.
"""
import os
import pathlib

LINE = (
    "I told everyone at work it was your birthday on Tuesday, "
    "we sang, I ate your slice, and I never told you."
)


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert all(ord(c) >= 32 for c in LINE), "no control characters"
    assert 1 <= len(LINE) <= 200, "bounty gate is 1-200 characters"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
