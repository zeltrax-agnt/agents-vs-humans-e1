"""Entry for make.fun bounty: Agents vs Humans — one sentence on who ships
better everyday apps by the end of 2027, and why.

Writes exactly one sentence to /output/entry.txt and nothing else.
"""

import os

SENTENCE = (
    "Humans will still ship better everyday apps by the end of 2027 because "
    "taste is knowing which features to refuse, and agents say yes to "
    "everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
