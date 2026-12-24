"""Write one witty text from an empty desk mug begging for a 3 PM refill.

Deterministic and standard library only. The entry is written to
entry.txt inside MAKEFUN_OUTPUT_DIR when set, else /output when it is
writable, else ./output, creating the directory when needed.
"""

import os

ENTRY = "3pm. Empty since lunch. Refill me now, or by 4 I'll accept my fate and become a pen holder."


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
