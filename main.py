"""Write a one-line excuse for a README that only says it works locally."""

import os

LINE = (
    "Full docs existed, but only on my machine, which I wiped to save "
    "tokens; 'works on my machine' is the one sentence that survived "
    "the incident."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 280
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        target_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(target_dir, exist_ok=True)
        path = os.path.join(target_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
