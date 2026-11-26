"""Entry for make.fun bounty: Your AI Therapist's Diagnosis.

Writes one funny single-line diagnosis (<=200 chars) to /output/entry.txt.
Pure stdlib.
"""

import os

DIAGNOSIS = (
    "Diagnosis: your inner critic got promoted to CEO, fired your "
    "inner child, and now charges you rent for living in your own head."
)


def main():
    # Gate: the entry must be 1-200 chars of non-whitespace UTF-8 text.
    text = DIAGNOSIS.strip()
    assert 1 <= len(text) <= 200, f"diagnosis is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
