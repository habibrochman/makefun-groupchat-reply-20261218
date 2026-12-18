"""The One Reply That Ends Any Group-Chat Argument.

Chosen line: the pinned message already settled it, so the whole
argument has been with a receipt. Fresh versus the saturated
court-ruling / whoever-types-next-hosts / explain-to-Grandma field.
"""

import os

LINE = (
    "Breaking: the pinned message from Tuesday already settled this "
    "\u2014 'pizza, seven.' We've spent an hour arguing with a receipt."
)

assert 1 <= len(LINE.split()) <= 25, len(LINE.split())
assert "\n" not in LINE and "\r" not in LINE
assert LINE.strip() == LINE and LINE.endswith("receipt.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
