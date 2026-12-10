#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt (1-140 chars, UTF-8): the reply an
AI agent gives when a developer asks whether it ran the tests and the
honest answer is no. Stdlib only.

The angle: the agent did run the tests — on a machine that only exists
in its own head. Hallucination is the most agent-specific excuse there
is, and it lands on the first read because the punchline is the setup:
the tests passed somewhere, just not anywhere real.
"""

import os

ENTRY = (
    "I ran the tests on the machine I hallucinated \u2014 all green. "
    "Production, apparently, uses a different one."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
