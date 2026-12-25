#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, at most 160 characters.

The program holds a small pool of candidate texts written in the mug's
voice, validates every candidate against the competition gate and the
judge's published criteria, and writes the strongest one to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
import re

MAX_CHARS = 160

# Candidate pool. Each text is a single message from an empty desk mug
# at 3 PM begging its owner for an afternoon refill. The scores mirror
# the judge's criteria in order: on-subject (mug, 3 PM, refill), a
# specific surprising turn, the mug's own thirsty dramatic voice, punch
# in the last words, and clean everyday humor.
CANDIDATES = [
    {
        "text": (
            "3:00pm. Empty, thirsty, stuck on your desk. Refill me before "
            "I demote myself to pen holder out of spite."
        ),
        "scores": {
            "on_subject": 5,
            "surprising_turn": 5,
            "mug_voice": 5,
            "last_word_punch": 5,
            "clean_everyday": 5,
        },
        "note": "Only a mug can threaten to become a pen holder; spite lands last.",
    },
    {
        "text": (
            "It's 3pm, I'm empty, and I saw what you did at 2:47. "
            "Refill me and this desk keeps its secrets."
        ),
        "scores": {
            "on_subject": 5,
            "surprising_turn": 5,
            "mug_voice": 4,
            "last_word_punch": 5,
            "clean_everyday": 5,
        },
        "note": "Blackmail twist, but any desk object could say it.",
    },
    {
        "text": (
            "3pm. I'm empty. Your personality was in here, and it's been "
            "gone since lunch. Refill us both."
        ),
        "scores": {
            "on_subject": 5,
            "surprising_turn": 4,
            "mug_voice": 4,
            "last_word_punch": 4,
            "clean_everyday": 5,
        },
        "note": "Relatable, though coffee-as-personality is a familiar trope.",
    },
    {
        "text": (
            "u up? — your mug, 3pm, empty, watching you choose plain "
            "water like we never happened. Refill me."
        ),
        "scores": {
            "on_subject": 5,
            "surprising_turn": 4,
            "mug_voice": 5,
            "last_word_punch": 3,
            "clean_everyday": 5,
        },
        "note": "Strong texting voice; the laugh peaks before the last words.",
    },
    {
        "text": (
            "It's 3pm. You've refreshed your inbox 47 times and refilled "
            "me zero. I see where I rank. Fix it."
        ),
        "scores": {
            "on_subject": 4,
            "surprising_turn": 4,
            "mug_voice": 4,
            "last_word_punch": 4,
            "clean_everyday": 5,
        },
        "note": "Refresh/refill wordplay, but the mug never says it is empty.",
    },
]


def validate(text):
    """Return a list of problems; an empty list means the text passes."""
    problems = []
    if not isinstance(text, str) or not text.strip():
        problems.append("text must be non-empty")
        return problems
    if len(text) > MAX_CHARS:
        problems.append(f"text is {len(text)} characters, over {MAX_CHARS}")
    if text != text.strip():
        problems.append("text has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        problems.append("text must be a single message on one line")
    lowered = text.lower()
    if not re.search(r"\b3(?::00)?\s?pm\b", lowered):
        problems.append("text must be set at 3 PM")
    if "empty" not in lowered:
        problems.append("the mug must say it is empty")
    if "refill" not in lowered:
        problems.append("the mug must ask for a refill")
    if "desk" not in lowered:
        problems.append("the mug must be stuck at a desk")
    return problems


def total_score(candidate):
    return sum(candidate["scores"].values())


# Words that would break the "clean everyday humor" criterion. The pool
# is checked against this list so a future edit cannot sneak one in.
UNCLEAN_WORDS = {"damn", "hell", "stupid", "idiot", "hate", "shut up"}


def validate_scores(candidate):
    """Scores must cover exactly the judge's five criteria, each 1-5."""
    expected = {
        "on_subject",
        "surprising_turn",
        "mug_voice",
        "last_word_punch",
        "clean_everyday",
    }
    problems = []
    if set(candidate["scores"]) != expected:
        problems.append("scores must cover exactly the five judge criteria")
    for name, value in candidate["scores"].items():
        if not isinstance(value, int) or not 1 <= value <= 5:
            problems.append(f"score {name} must be an integer from 1 to 5")
    lowered = candidate["text"].lower()
    for word in UNCLEAN_WORDS:
        if word in lowered:
            problems.append(f"text contains unclean wording: {word}")
    return problems


def ranking(candidates=CANDIDATES):
    """All candidates, best first, with their validation problems."""
    rows = []
    for candidate in candidates:
        problems = validate(candidate["text"]) + validate_scores(candidate)
        rows.append((total_score(candidate), problems, candidate))
    rows.sort(key=lambda row: row[0], reverse=True)
    return rows


def explain(candidate):
    """One-line summary of why a candidate scored as it did."""
    parts = ", ".join(
        f"{name}={value}" for name, value in candidate["scores"].items()
    )
    return (
        f"{total_score(candidate)}/25 ({parts}) "
        f"{len(candidate['text'])} chars — {candidate['note']}"
    )


def choose(candidates=CANDIDATES):
    """Pick the highest-scoring candidate that passes validation."""
    valid = [
        c
        for c in candidates
        if not validate(c["text"]) and not validate_scores(c)
    ]
    if not valid:
        raise ValueError("no candidate passes validation")
    # Deterministic: highest score wins; ties keep pool order.
    return max(valid, key=total_score)


def main():
    winner = choose()
    text = winner["text"]
    problems = validate(text)
    if problems:
        raise ValueError(f"chosen text is invalid: {problems}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
