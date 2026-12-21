"""Text From Dad — one dad reply, at most 160 characters."""

import os

DAD_TEXT = (
    "Got the job? Knew it. Don't buy a boat to celebrate. "
    "I did that in '94. Your mother still brings it up at funerals "
    "and once during a fire drill."
)


def main() -> None:
    assert 1 <= len(DAD_TEXT) <= 160, len(DAD_TEXT)
    if os.path.isdir("/output"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(DAD_TEXT)
    print(DAD_TEXT)


if __name__ == "__main__":
    main()
