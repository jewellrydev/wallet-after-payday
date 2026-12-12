"""Your Wallet the Day After Payday: One Honest Line.

Draft thinking: the wallet speaks the morning after payday. Winner pattern
for these one-liners is a named person, an exact amount and place, a
promise that got broken, and a consequence that lands on a person -- not a
generic "I'm broke" joke. Candidates compared: (1) rent promised as
"already covered" then $86 of wings for Marcus at Buffalo Wild Wings,
leaving $4 and the landlord's text; (2) a list of receipts/autopay/Venmo
debt; (3) a $47 round for coworkers at O'Malley's, then begging bus fare.
Candidate 1 wins: broken promise, specific spend, and the landlord's text
as the escalating consequence.
"""

import os

ENTRY = "You told your landlord rent was 'already covered,' then dropped $86 on wings for Marcus at Buffalo Wild Wings — now I'm $4, three receipts, and his '?' text."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
