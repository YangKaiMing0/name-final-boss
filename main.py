"""Write the final boss name for the make.fun "Name the Final Boss" bounty.

The entry is a single original boss name, written deterministically to
/output/entry.txt. Nothing is read from the network, the environment, or
any file outside this repository.
"""

import os

BOSS_NAME = "The Last Choir"


def main() -> None:
    # The gate requires 1-60 characters, not only white space, and the
    # judge brief asks for a name of one to three words: check both here
    # so a bad name fails loudly instead of reaching the judge.
    assert 1 <= len(BOSS_NAME) <= 60
    assert BOSS_NAME.strip() == BOSS_NAME and BOSS_NAME
    assert 1 <= len(BOSS_NAME.split()) <= 3
    output_path = os.path.join("/output", "entry.txt")
    os.makedirs("/output", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
