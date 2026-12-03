"""Trust-fall office joke — a one-line entry for make.fun.

The gag works because a trust fall is supposed to prove the team has
your back, and here the whole team quietly agrees, in the same instant,
to do the opposite. The second half of the line then treats that silent
mutiny as a formal matter: HR opens an investigation, as if a group of
colleagues all stepping aside at once were a mystery instead of a
decision everyone made together. That clash — a playful exercise, a
solemn inquiry — is where the laugh sits. This script only guards the
line and writes it out; the joke itself never changes.
"""

import os
import sys

JOKE = (
    "Our team-building exercise was a trust fall, and HR is still "
    "investigating why everyone stepped aside at the same time."
)

CHAR_LIMIT = 200
DESTINATION = "/output/entry.txt"
SENTENCE_MARKS = ".!?"
OFFICE_WORDS = ("hr", "team", "office", "colleague", "manager")


def character_count(text):
    """Return how many characters the line holds."""
    return len(text)


def mentions_the_office(text):
    """True when the line names something recognisably from work."""
    lowered = text.lower()
    return any(word in lowered for word in OFFICE_WORDS)


def looks_like_one_line(text):
    """True when the text holds no line break at all."""
    return "\n" not in text and "\r" not in text


def check_joke(text):
    """Refuse anything that breaks the brief, with a plain reason."""
    if not isinstance(text, str):
        raise TypeError("the entry must be text")
    if text == "":
        raise ValueError("the entry must not be empty")
    if text != text.strip():
        raise ValueError("the entry must not start or end with a space")
    if character_count(text) > CHAR_LIMIT:
        raise ValueError(
            "the entry is %d characters, above the %d limit"
            % (character_count(text), CHAR_LIMIT)
        )
    if not looks_like_one_line(text):
        raise ValueError("the entry must fit on exactly one line")
    if "  " in text:
        raise ValueError("the entry must not hold two spaces in a row")
    for letter in text:
        code = ord(letter)
        if code < 32 or code == 127:
            raise ValueError("the entry must not hold control characters")
    if not mentions_the_office(text):
        raise ValueError("the entry must name an office detail")
    if text[-1] not in SENTENCE_MARKS:
        raise ValueError("the entry must close with a sentence mark")


def save_entry(text):
    """Write the checked line to the output file and report it."""
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(text)
    return DESTINATION


def main():
    check_joke(JOKE)
    path = save_entry(JOKE)
    print(JOKE)
    print("wrote %d characters to %s" % (character_count(JOKE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
