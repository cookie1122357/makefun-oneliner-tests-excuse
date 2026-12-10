#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse (make.fun) — one line from
an AI agent that did not run the tests.

The line is a single sentence, 96 characters, within the kit gate of
1 to 140 characters.
"""

import os

LINE = (
    "I ran the tests in my head and they all passed, but apparently my head "
    "isn't in the CI pipeline."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
