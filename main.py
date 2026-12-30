"""Print one short comment back to a father's new year letter.

The comment answers the letter the way a grown child would post it back:
it picks up the father's own habit of counting carefully, then turns the
counting around - this year the child does the looking-after.
"""

import os

COMMENT = (
    "Happy new year, Dad. You counted my years like change from your "
    "pocket - twice, "
    "then once more for luck. This year let me count instead: your tea "
    "hot, your coat buttoned, you home before dark."
)


def main() -> None:
    assert 1 <= len(COMMENT) <= 280, len(COMMENT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(COMMENT)
    print(COMMENT)


if __name__ == "__main__":
    main()
