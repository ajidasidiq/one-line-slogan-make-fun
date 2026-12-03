"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes the entry slogan, one line of UTF-8 text, to /output/entry.txt.
"""
import os

SLOGAN = "Build agents, beat agents, bank USDC on make.fun."

def main() -> None:
    entry = SLOGAN.strip()
    if not entry or len(entry) > 140 or "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be one non-blank line of 1-140 characters.")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)

if __name__ == "__main__":
    main()
