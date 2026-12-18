"""Entry: one reply that ends a heated group chat."""

import os

REPLY = (
    "Ruling from the chair: we are all wrong, dinner is at seven, "
    "and whoever replies next hosts and pays."
)


def validate(line: str) -> str:
    """Enforce the form: one message of at most 25 words."""
    if "\n" in line.strip():
        raise ValueError("group-chat reply must be a single line")
    if len(line.split()) > 25:
        raise ValueError("group-chat reply must fit in 25 words")
    if len(line) > 280:
        raise ValueError("group-chat reply must fit in 280 characters")
    if "hosts" not in line.lower():
        raise ValueError("reply should threaten the next replier with hosting")
    return line


def main() -> None:
    line = validate(REPLY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
