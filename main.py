"""The Office One-Liner Open — one short joke about office life.

Writes a single office one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).

The line is a deadpan reduction: one concrete office detail
(lumbar support) plus one twist (the job offers none).
"""

import os

LINE = "My chair has lumbar support. My job has none."

MAX_CHARS = 280


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
