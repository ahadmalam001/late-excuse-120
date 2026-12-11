# The Funniest One-Line Excuse for Being Late
#
# Entry program for the make.fun bounty "The Funniest One-Line Excuse for Being Late"
# (u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010).
#
# What it does: it writes one line (at most 120 characters) to
# /output/entry.txt, exactly as the bounty asks. The house judge
# compares that line against other entries two at a time.
#
# Standard library only, no network, deterministic: the same line
# every run.

import os

# The one line (104 characters, inside the 1-120 gate).
LINE = "Sorry I'm late — my alarm went off, I negotiated, and it accepted my offer to be someone else's problem."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
