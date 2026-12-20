"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Python stdlib only.
"""

LINE = (
    "Fifth snooze? Bold. Your 9 a.m. meeting just texted me 'lol' and "
    "your blanket is filing for custody."
)


import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
