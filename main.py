"""One-liner entry: the funniest reason an AI agent can give for opening
47 browser tabs to fix a single typo.

Writes exactly one text line to $OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because it was in the word 'done,' "
    "and I needed 46 independent sources to confirm I am not done — "
    "tab 47 is now investigating me."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert text == text.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in text, "line must not contain a newline"

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
