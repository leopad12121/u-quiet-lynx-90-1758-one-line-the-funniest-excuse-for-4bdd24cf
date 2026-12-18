"""Write the goose-negotiation excuse to entry.txt.

Deterministic and dependency-free: the same line is produced
on every run, wherever the output directory points.
"""

import os

# Two halves: the hostage situation, then the ransom and
# the arrival that tells the manager the wait is over.
SETUP = "A goose held my street hostage and negotiations "
PAYOFF = "required all of my toast. Walking in now."
ENTRY = SETUP + PAYOFF


def output_folder():
    """Where the runner wants entry.txt to land."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ENTRY)
    # Verify the bytes on disk before declaring success;
    # a short write should fail here, not at grading time.
    with open(path, encoding="utf-8") as stream:
        saved = stream.read()
    assert saved == ENTRY, "entry.txt was not written in full"
    print(f"entry.txt: {len(saved)} characters")


if __name__ == "__main__":
    main()
