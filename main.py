"""One-Line Office Joke Laugh-Off — make.fun entry.

A single joke about office life: the trust fall at team building.
Written to /output/entry.txt.
"""

import os

LINE = (
    "Our team-building exercise was a trust fall, and HR is still "
    "investigating why everyone stepped aside at the same time."
)

MAX_CHARS = 200


def validate(text):
    """Enforce every gate in the brief before anything is written."""
    if not text:
        raise ValueError("entry must not be empty")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if "HR" not in text and "team" not in text.lower():
        raise ValueError("entry must name an office detail")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence mark")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
