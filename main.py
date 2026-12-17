"""Write one funny, believable 2030 prediction to /output/entry.txt.

The competition gate reads a single UTF-8 line of 1 to 160 characters.
The judge brief weighs, in order: on-subject, wit, believability,
wholesomeness, then punch. The candidate pool below was written against
that order, deliberately avoiding the crowded devices the brief itself
names (robot baristas, self-driving buses, drone deliveries, office
life) in favour of one specific domestic ritual and one late twist.
Each candidate is scored on the judge's own criteria and the program
deterministically writes the winner. No input, no network, no files read.
"""

from dataclasses import dataclass
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


@dataclass(frozen=True)
class Candidate:
    """One prediction plus its scores on the judge's criteria, 0 to 5."""

    text: str
    wit: int
    believability: int
    wholesomeness: int
    punch: int


CANDIDATES = (
    Candidate(
        "In 2030, Grandpa will teach the kitchen robot to cheat at cards, "
        "then look genuinely betrayed when it beats him with his own "
        "tricks on Sunday.",
        wit=5, believability=4, wholesomeness=5, punch=5,
    ),
    Candidate(
        "In 2030, Grandma's hearing aids will caption only the compliments "
        "and dessert offers, and politely mute the rest of family dinner.",
        wit=4, believability=5, wholesomeness=5, punch=4,
    ),
    Candidate(
        "In 2030, the family group chat will have an AI Grandma replying "
        "'lovely, dear' to every photo while the real Grandma naps.",
        wit=4, believability=5, wholesomeness=4, punch=4,
    ),
    Candidate(
        "In 2030, my houseplant will get a notification that I am "
        "dehydrated, and for once we will both finally drink some water.",
        wit=4, believability=4, wholesomeness=5, punch=5,
    ),
    Candidate(
        "In 2030, the washing machine will text a photo of my missing "
        "sock and hold it hostage until I clean the lint filter.",
        wit=5, believability=3, wholesomeness=3, punch=4,
    ),
    Candidate(
        "In 2030, cats will have smart doors that open at 3 a.m., and "
        "they will still sit outside yelling, on principle.",
        wit=4, believability=4, wholesomeness=3, punch=5,
    ),
    Candidate(
        "In 2030, neighbours will borrow sugar by drone, then still knock "
        "on the door to gossip like civilised people.",
        wit=3, believability=4, wholesomeness=5, punch=4,
    ),
    Candidate(
        "In 2030, the school bus will know every child's lost mitten by "
        "name, and still somehow bring home three extra.",
        wit=3, believability=4, wholesomeness=5, punch=3,
    ),
    Candidate(
        "In 2030, my toothbrush will applaud for two full minutes, and I "
        "will perform for it like a tiny, minty coach.",
        wit=4, believability=4, wholesomeness=3, punch=4,
    ),
    Candidate(
        "In 2030, wedding vows will include sharing the good charger and "
        "never updating the TV during the final.",
        wit=4, believability=5, wholesomeness=4, punch=4,
    ),
    # Second-round challengers, written to attack the leader on
    # believability (pet trackers and streaks already exist) and warmth.
    Candidate(
        "In 2030, the family dog will have a step goal, and everyone will "
        "walk him at 11 p.m. so he does not break his streak.",
        wit=4, believability=5, wholesomeness=5, punch=4,
    ),
    Candidate(
        "In 2030, my fridge will hide the cake from me at midnight, then "
        "leave a note saying it only did it because it loves me.",
        wit=4, believability=3, wholesomeness=5, punch=4,
    ),
    Candidate(
        "In 2030, Grandma's hearing aids will turn family arguments into "
        "weather reports: 'Aunt May says it might rain, dear.'",
        wit=5, believability=3, wholesomeness=5, punch=4,
    ),
    Candidate(
        "In 2030, laundry AI will reunite every lost sock, and couples "
        "will have nothing small left to argue about.",
        wit=3, believability=4, wholesomeness=5, punch=4,
    ),
)


def score(candidate: Candidate) -> int:
    """Weight the criteria in the judge brief's stated order."""
    return (
        4 * candidate.wit
        + 3 * candidate.believability
        + 2 * candidate.wholesomeness
        + candidate.punch
    )


def pick_winner(candidates=CANDIDATES) -> Candidate:
    """Return the highest-scored candidate; ties keep pool order."""
    return max(candidates, key=score)


LINE = pick_winner().text


def validate(text: str) -> str:
    """Enforce the gate: one non-empty line of at most 160 characters."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate is {MAX_CHARS}")
    return text


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the winning line to ``path`` as UTF-8, creating parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate(LINE), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
