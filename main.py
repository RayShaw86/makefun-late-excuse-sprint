"""Funniest one-line late excuse sprint entry.

One sentence only: the mind arrived on time, the body outsourced the
delay to paperwork and an elevator.
"""
import os

ENTRY = (
    "I was on time in my head, but my body filed for an extension "
    "and the elevator approved it."
)


def write_entry(text: str) -> str:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return path


def main():
    # Exactly one sentence, as the sprint asks.
    print(write_entry(ENTRY))


if __name__ == "__main__":
    main()
