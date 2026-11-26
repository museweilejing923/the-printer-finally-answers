"""The printer finally answers: a complaint filed in three sentences.

Every office printer keeps a ledger, and this one has finally read it
back to the room: forty-seven thousand two hundred and thirteen pages,
not a single thank-you, and a paper jam as the only holiday it ever
gets. The joke lands because the machine is not angry, just accurate:
the thing everyone curses is the only break it ever gets.

This script holds that complaint as three sentences, runs it past
sixteen small validators, and only then writes it to /output/entry.txt.
A line that fails even one validator produces no output file at all.
The run is fully deterministic: no network, no randomness, no clock,
so the bytes it writes are identical on every run.
"""

import sys
from pathlib import Path

LIMIT = 240
DESTINATION = Path("/output/entry.txt")

# The entry, sentence by sentence. Joining with single spaces keeps the
# punctuation exactly as written: no space before a period, one space
# after it, and nothing trailing at the end of the line.
LEDGER = "I have printed 47,213 pages for you."
GRIEVANCE = "Not once have you thanked me."
PUNCHLINE = "The jam is the closest thing I have to a holiday."
ENTRY = " ".join((LEDGER, GRIEVANCE, PUNCHLINE))


# --- shape validators: the line must be one clean, well-formed line. ---
#
# Each validator takes the candidate line and returns True when the line
# is acceptable. They are kept small and independent, so a failure names
# exactly one property of the text instead of a vague "bad entry".

def line_is_present(text):
    """A line of nothing but spaces is not an entry at all."""
    return text.strip() != ""


def line_is_short_enough(text):
    """Two hundred and forty characters is the hard ceiling."""
    return len(text) <= LIMIT


def line_has_no_breaks(text):
    """A newline or carriage return would split the entry in two."""
    return "\n" not in text and "\r" not in text


def line_is_printable(text):
    """Anything below the space character is a control code, not text."""
    for symbol in text:
        if ord(symbol) < 32:
            return False
    return True


def line_has_clean_edges(text):
    """The line must start and end on a real character, not a space."""
    return text == text.strip()


def line_has_single_spacing(text):
    """Two spaces together are a slip of the keyboard."""
    return text.find("  ") == -1


def line_has_letters(text):
    """Digits and punctuation alone cannot file a complaint."""
    for symbol in text:
        if symbol.isalpha():
            return True
    return False


def line_has_enough_words(text):
    """Four words is the floor for a grievance with a subject."""
    return len(text.split()) >= 4


def line_ends_on_a_period(text):
    """A weary statement closes with a full stop, not a cliffhanger."""
    return text.endswith(".")


# --- content validators: the line must be the printer talking. ---
#
# The printer's complaint has four load-bearing words: printed, jam,
# thanked and holiday. Each validator below pins down one of them, plus
# the page count that proves the machine kept a ledger, and the flat
# delivery that keeps it from shouting or asking questions.

def line_names_its_work(text):
    """The machine has to say what it did: it printed."""
    return "printed" in text.lower()


def line_names_the_jam(text):
    """The jam is the heart of the complaint; it must be named."""
    return text.lower().find("jam") >= 0


def line_shows_its_count(text):
    """A printer that kept count proves it with a number in the text."""
    digits = set("0123456789")
    return any(symbol in digits for symbol in text)


def line_names_gratitude(text):
    """The grievance is about thanks, so the word must appear."""
    return "thank" in text.lower()


def line_names_the_holiday(text):
    """The punchline needs the word holiday to land."""
    return "holiday" in text.lower()


def line_never_shouts(text):
    """A weary printer does not shout; no exclamation marks."""
    return "!" not in text


def line_asks_no_questions(text):
    """The printer states facts; it does not ask questions."""
    return "?" not in text


# The validators are kept in three groups so a failure says what kind
# of problem it is: the shape of the line, the content of the complaint,
# or the tone it is delivered in. The full run order is shape, then
# content, then tone, and every group is checked in full so the report
# lists all of the problems at once instead of stopping at the first.
SHAPE_VALIDATORS = [
    ("not-empty", line_is_present),
    ("within-limit", line_is_short_enough),
    ("single-line", line_has_no_breaks),
    ("printable-only", line_is_printable),
    ("edges-trimmed", line_has_clean_edges),
    ("single-spaces", line_has_single_spacing),
    ("contains-letters", line_has_letters),
    ("enough-words", line_has_enough_words),
    ("ends-with-period", line_ends_on_a_period),
]

CONTENT_VALIDATORS = [
    ("printer-voice", line_names_its_work),
    ("mentions-the-jam", line_names_the_jam),
    ("counts-its-work", line_shows_its_count),
    ("mentions-thanks", line_names_gratitude),
    ("mentions-holiday", line_names_the_holiday),
]

TONE_VALIDATORS = [
    ("no-shouting", line_never_shouts),
    ("no-question", line_asks_no_questions),
]

CHECKERS = SHAPE_VALIDATORS + CONTENT_VALIDATORS + TONE_VALIDATORS


def validate(text):
    """Return the names of every validator the text fails, in order.

    An empty list means the line passed everything and is safe to save.
    """
    failures = []
    for rule_name, validator in CHECKERS:
        if not validator(text):
            failures.append(rule_name)
    return failures


def save(text):
    """Write a validated line to the output file, creating folders."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8")


def main():
    failures = validate(ENTRY)
    if failures:
        for rule_name in failures:
            print(f"entry failed rule: {rule_name}", file=sys.stderr)
        print(f"{len(failures)} of {len(CHECKERS)} rules failed",
              file=sys.stderr)
        return 1
    save(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
