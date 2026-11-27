#!/usr/bin/env python3
"""Entry #208 — Weirdest Job Title: Blind Judge Showdown.

Writes one weird job title to /output/entry.txt and to a copy in this
directory. No network access; the title is a plain constant.
"""

from pathlib import Path

TITLE = "Senior Apologizer for Other People's Dogs"


def check_gate(text: str) -> None:
    """Assert the competition gate before anything is written."""
    assert isinstance(text, str)
    assert 1 <= len(text) <= 60, f"title must be 1-60 chars, got {len(text)}"
    assert text.strip(), "title must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "title must be a single line"
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    check_gate(TITLE)
    data = (TITLE + "\n").encode("utf-8")

    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)

    local_copy = Path(__file__).resolve().parent / "entry.txt"
    local_copy.write_bytes(data)

    print(f"Wrote {len(TITLE)} chars to {out_path} and {local_copy}")


if __name__ == "__main__":
    main()
