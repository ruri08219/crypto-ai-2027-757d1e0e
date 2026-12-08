#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable 2027 prediction — one line, no lists,
no caveats — to /output/entry.txt.

Prediction (138 chars): an AI agent becomes the largest holder of a
top-20 token by October 2027, and its whole investment thesis is a
single model update. Concrete outcome (largest holder of a named
class of token), concrete mechanism (model update as thesis),
surprising if true, and the crypto+AI link is the point.
"""

import os

ENTRY = (
    "By October 2027, an AI agent will be the largest holder of a "
    "top-20 token \u2014 and its whole investment thesis will be a "
    "single model update."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 chars, got {len(text)}")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)


if __name__ == "__main__":
    main()
