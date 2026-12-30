"""Write a one-sentence excuse in the voice of the bus itself.

The entry answers a very particular accusation: the bus drove straight
past a waiting rider who was standing at the stop and waving.  The joke
therefore has to be spoken by the bus, not by its driver, and it has to
land inside a single line without any trailing explanation.

Several candidate personalities were considered while drafting:

* a sheepish bus that mistook the rider for part of its reflection in
  a shop window after showing off freshly washed side panels;
* a distracted bus undone by a passenger unwrapping a kebab in seat
  nine, which is a fine image but lets the bus off too easily;
* a smug bus that saw the rider perfectly well and chose not to stop,
  which gives the line a clear character and a sharper final turn.

The smug version won because the wing mirror proves the bus noticed,
the timetable gives it an everyday excuse to hide behind, and the
closing word turns the whole apology upside down.
"""

import os
import sys


# Final sentence, polished from an earlier draft that ended on the bus
# waiting twelve years to be called express.  Reframing "express" as
# the first compliment the bus has had in twelve years makes the smug
# personality land harder, and ending on "by stopping" puts the turn
# in the very last words.  It is kept as a named constant so the
# validation below can check exactly what will be written to disk.
ENTRY = (
    "I saw you waving perfectly well in my wing mirror, but my "
    "timetable called me express today, and I wasn't about to ruin "
    "the first compliment I've had in twelve years by stopping."
)


def validate(sentence):
    """Check the competition constraints before writing anything.

    The sentence must be between 1 and 280 UTF-8 characters long, must
    end with a single terminal period, and must contain no other
    sentence-ending punctuation that could make it look like more than
    one sentence.  Abbreviations with periods are avoided for the same
    reason.
    """
    if not 1 <= len(sentence.encode("utf-8")) <= 280:
        raise ValueError("entry must be 1-280 UTF-8 characters")
    if not sentence.endswith("."):
        raise ValueError("entry must end with a period")
    if sentence.count(".") != 1:
        raise ValueError("entry must contain exactly one period")
    if "!" in sentence or "?" in sentence:
        raise ValueError("entry must be a single declarative sentence")
    if "\n" in sentence or sentence != sentence.strip():
        raise ValueError("entry must be one clean line")
    return sentence


def output_path():
    """Return /output/entry.txt when possible, else a local fallback.

    On the judging machine the output directory is /output, which may
    not exist yet, so it is created here.  When running locally in a
    checkout where /output cannot be created or written, fall back to
    entry.txt in the current directory so the script still works.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def main():
    """Validate the sentence, write it out, and echo it for checking."""
    sentence = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print(sentence)
    print(f"({len(sentence.encode('utf-8'))} UTF-8 characters -> {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
