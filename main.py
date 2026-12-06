"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
Stdlib only. The entry is one line, no trailing newline.
"""

import os

ENTRY = "My agent wrote 400 lines to fix a typo, then asked if I wanted it to keep going."


def main() -> None:
    # Gate guard, mirroring the kit's scorer: 1-280 UTF-8 chars, one line,
    # not only whitespace. The turn ("keep going") must stay the last words.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.endswith("keep going."), "punchline must land in the last words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read-back byte-identity check: what the grader reads must be the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "read-back differs from entry"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
