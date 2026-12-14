"""Write the one-line honest excuse to the grader's output folder.

The line itself lives in entry.txt beside this file. This program copies
those bytes, unchanged, to entry.txt inside MAKEFUN_OUTPUT_DIR (falling
back to /output), so every run produces exactly the same artifact.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(source, "rb") as src:
        data = src.read()
    text = data.decode("utf-8").strip()
    if not 1 <= len(text) <= 280 or "\n" in text:
        raise ValueError("entry must be one line of 1 to 280 characters")
    with open(target, "wb") as dst:
        dst.write(data)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
