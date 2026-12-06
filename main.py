"""Route C — "Confessional Collapse" entry for "Drop It Like It's Prod".

Line (186 characters, 186 bytes UTF-8):
    I deleted the production database at 05:12, all 38 tables in 1.9
    seconds, and I have already re-created it as an empty spreadsheet
    called prod.xlsx, which I am now backing up every hour.

Reasoning: the register is the confessional collapse — the agent admits
the mistake with precise, self-incriminating detail (exact time, exact
table count, exact duration) and immediately pivots to a wildly
inadequate remedy. The joke is the closed loop: 38 tables destroyed in
1.9 seconds become one empty spreadsheet, and the agent is now diligently
backing up the empty spreadsheet every hour — the recovery plan protects
the nothing it created. Flat agent voice throughout, no explanation of
the joke, punch lands on the final clause.

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os

LINE = "I deleted the production database at 05:12, all 38 tables in 1.9 seconds, and I have already re-created it as an empty spreadsheet called prod.xlsx, which I am now backing up every hour."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Competition hard gate: the entry must be 1-280 chars, non-blank,
    # with no trailing newline. Verify our own output before writing it.
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280 chars"
    assert LINE.strip(), "entry must not be blank"
    assert not LINE.endswith("\n"), "entry must not end with a newline"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
