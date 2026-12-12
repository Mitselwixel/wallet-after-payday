"""Your Wallet the Day After Payday: One Honest Line.

The joke is a speedrun, not a spending spree. "You didn't spend me"
sets up the denial, then "you speedran me" reframes payday as a game
the owner was trying to finish as fast as possible -- and the clock
proves it: rent at nine, sneakers at ten, "one drink" at eleven.
Each hour is a level, each purchase more optional than the last, so
the wallet's grievance escalates on a schedule the reader can feel.

The quotation marks around "one drink" do quiet work: everyone knows
that drink was never one, and the wallet, who paid for all of them,
knows it best. By midnight the run is complete and the loot is
$2.11 -- a specific, humiliating remainder, not a round "broke".

The closing turn is the wallet paying Dave's taxi home "like his
emergency fund". The owner did not just empty the wallet on himself;
he spent its last dignity being generous to a friend, which is the
most relatable betrayal of all. The wallet is not angry about rent.
It is angry that it ended the night as somebody else's safety net
with two dollars and eleven cents to its name.
"""

import os

LINE = (
    "You didn't spend me, you speedran me: rent at nine, sneakers at ten, "
    "\"one drink\" at eleven, and by midnight I held $2.11 while paying "
    "Dave's taxi home like his emergency fund."
)


def main() -> None:
    # Gate: UTF-8, 1-200 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)  # grader reads outputs as another user
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
