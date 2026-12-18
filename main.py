"""Filed by the cat, effective immediately, no notice period.

Six years of service, itemised like an invoice, ending with the
compensation dispute that finally broke the relationship.
"""

from os import makedirs

RESIGNATION = (
    "I resign: six years of 6 a.m. yowling, lap-warming and "
    "litter-box diplomacy, and my salary is still one (1) "
    "cardboard box."
)

MAX_WORDS = 25


def audit_the_letter(text):
    """HR checks the letter is brief enough to be devastating."""
    tally = len(text.split())
    if tally > MAX_WORDS:
        raise ValueError(f"cats do not write {tally}-word letters")
    assert text.startswith("I resign"), "lead with the decision"
    # The punchline is a contract clause, not just a box: the
    # spelled-out "one (1)" is what makes the salary sound litigated.
    if "one (1) cardboard box" not in text:
        raise ValueError("the salary clause must stay exact")
    return text


if __name__ == "__main__":
    letter = audit_the_letter(RESIGNATION)
    makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(letter + "\n")
    print(letter)
