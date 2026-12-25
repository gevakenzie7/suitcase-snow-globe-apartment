"""Suitcase one-line entry for the make.fun bounty.

One mechanism only: two counted numbers collide -- eleven
shirts carried through four airports against the three actually
worn -- and the suitcase is still unopened by the door on day
six, so a souvenir snow globe has seen more of the apartment
than the suitcase that hauled everything home. The sting lands
on the last words: I have.
"""

from pathlib import Path

ENTRY = (
    "Day six by the door: you wore three of the eleven shirts I "
    "carried through four airports \u2014 the snow globe has seen "
    "your apartment more than I have."
)
CAP = 160


def validate(entry: str) -> None:
    # The collision is the joke: carried versus worn must both
    # stay counted, or the grievance turns into generic packing.
    assert "three of the eleven shirts" in entry, "missing counted collision"
    assert "four airports" in entry, "missing hauled distance"
    assert entry.startswith("Day six by the door:"), "still unopened, present tense"
    assert entry.endswith("I have."), "sting must land on the last words"
    assert "snow globe" in entry, "the witness that replaced the suitcase"


def main() -> None:
    validate(ENTRY)
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap {CAP}"
    assert "\n" not in ENTRY, "entry must stay one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"wrote {len(ENTRY)}/{CAP} characters to {out}")


if __name__ == "__main__":
    main()
