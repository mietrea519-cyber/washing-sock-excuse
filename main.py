"""One-line excuse from a washing machine caught eating a sock.

The joke is built on a petty, specific grudge rather than a generic
lost-sock gag: the owner habit (wet towels left rotting inside the drum),
the particular sock kept as revenge, and a punchline in the back half
that turns the owner's neglect back on them through smell, the one
sense a washing machine would know intimately.
"""

import os

LINE = (
    "You left wet towels rotting in me for two days again, so I kept "
    "your favourite striped sock — now you know exactly what abandonment smells like."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
