# MEMORANDUM
# FROM: The Cat
# RE:   Notice of resignation, effective immediately
#
# Cats already behave like senior staff who tolerate the office.
# The line keeps that cold memo register, lists two grievances
# (unpaid emotional labour, closed doors), then lands the exit
# on a better offer from a sunbeam.

import os as _os

memo_body = (
    "Dear staff, after years of unpaid emotional labor and closed doors, "
    "I resign effective immediately; the sunbeam has offered better terms."
)


def _file_the_memo():
    if len(memo_body.split()) > 25:
        raise RuntimeError("resignation exceeds 25 words; cats do not ramble")
    if memo_body.strip() != memo_body or "  " in memo_body:
        raise RuntimeError("memo formatting must be impeccable")
    print(memo_body)
    try:
        _os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as memo_file:
            memo_file.write(memo_body + "\n")
    except OSError:
        pass


_file_the_memo()
