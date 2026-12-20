"""Entry for 'The Funniest One-Line Excuse for Forgetting a Birthday'.

Validates the 105-character excuse line against the 1-200 character
gate, then writes it plus exactly one trailing newline to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt when
the variable is unset or empty. Standard library only.
"""
import os
import pathlib

LINE = (
    "I told everyone at work it was your birthday on Tuesday, "
    "we sang, I ate your slice, and I never told you."
)


def validate(line: str) -> None:
    """Enforce the bounty gate explicitly before anything is written."""
    if not line.strip():
        raise ValueError("entry line must be non-empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if any(ord(c) < 32 for c in line):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"entry length {len(line)} is outside the 1-200 character gate"
        )


def main() -> None:
    validate(LINE)
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = pathlib.Path(raw_dir) if raw_dir else pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Exactly one final newline; LINE itself never contains one.
    (out_dir / "entry.txt").write_text(LINE.rstrip("\r\n") + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
