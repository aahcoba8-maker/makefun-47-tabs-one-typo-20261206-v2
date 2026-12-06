"""47 Tabs, One Typo — one-line entry.

The program writes a single excuse: the reason an AI agent gives for
opening 47 browser tabs to fix one typo. The joke lives in the line
itself; this code only delivers it to the grader's output file.
"""

import os

LINE = "I opened 47 tabs to fix one typo because tab 12 warned me the typo was load-bearing and I do not argue with load-bearing typos."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be a single non-blank line")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
