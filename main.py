#!/usr/bin/env python3
"""Entry for make.fun bounty: The End Is Nigh: Funniest Doomsday Prediction"""
import os

TEXT = "The world ends on Tuesday, 14 February 2045 — Valentine's Day, when the AI running the power grid finally reads all our love letters and dies of secondhand embarrassment."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
