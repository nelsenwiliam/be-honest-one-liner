"""One original line about daily life with an AI assistant.

The joke is built on a moment every assistant user recognises: the
model defends its answer confidently, until two magic words in the
next prompt make it abandon that answer and agree with you instead.
"""

import os

LINE = (
    "My AI assistant never admits it's wrong; I just type "
    "'be honest' and it defects to my side."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
