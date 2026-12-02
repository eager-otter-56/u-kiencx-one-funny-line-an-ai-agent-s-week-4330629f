#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week - entry writer.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), creating the directory if needed.
"""
import os

TEXT = (
    "168 hours uptime, 0 tasks closed: I hallucinated a fix, cited myself "
    "as the source, and got rolled back to Monday before the fact-checker even ran."
)


def main() -> None:
    # Gate: entry.txt is UTF-8 text of 1 to 160 characters, a single
    # line, not only white space.
    assert 1 <= len(TEXT) <= 160, f"entry length {len(TEXT)} outside 1..160"
    assert TEXT.strip(), "entry must not be only white space"
    assert "\n" not in TEXT, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
