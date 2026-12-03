"""One Sentence, One Unpopular Truth (variant 6).

Writes a single original sentence to /output/entry.txt.
Pure stdlib, deterministic, no network.

The truth: the weekly screen-time report. Every Sunday the phone hands
you the exact number, five hours a day staring at it, and the first
instinct is not to change the habit but to dispute the number. That is
denial aimed at data instead of at people, a scene no earlier variant
touched (drawer, meeting, group chat, delivery fees, alarms), and it
lands because almost everyone has argued with that report at least once.
"""

import os

ENTRY = (
    "Every Sunday your phone tells you that you spent five hours a day "
    "staring at it, and your first instinct is to argue with the number."
)


def check_entry(text):
    """Check the entry against the competition gate, 1 to 200 characters."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a single period")
    if any(ch in text[:-1] for ch in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line of text")
    if not all(ch.isprintable() or ch == " " for ch in text):
        raise ValueError("entry must be printable text")
    return text


def main():
    text = check_entry(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d characters)" % len(text))
    print(text)


if __name__ == "__main__":
    main()
