"""One-Line Memecoin Pitch entry ($RETRY).

Writes the single-sentence pitch to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when unset). Standard library only.
"""

import os

ENTRY = "$RETRY: the only coin that pays you to press the same button twice, since the first click was just a practice run and the second one is the real trade."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
