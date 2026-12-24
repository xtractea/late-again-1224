#!/usr/bin/env python3
"""Late again: the one line. A triple pile-up everyone has lived."""

# Three escalating betrayals, each one ordinary, together fatal:
# the phone, the elevator, the bus.
PILE_UP = (
    "I left early, but my phone updated,",
    "my elevator toured every floor like it was collecting gossip,",
    "and my bus left like it had somewhere better to be.",
)


def assemble(parts):
    line = " ".join(parts)
    assert "\n" not in line, "one line only"
    assert len(line) <= 160, f"{len(line)} chars, limit 160"
    assert line.startswith("I left early"), "innocence first, chaos second"
    assert line.count(",") == 3, "triple rhythm: setup, setup, punchline"
    return line


if __name__ == "__main__":
    print(assemble(PILE_UP))
