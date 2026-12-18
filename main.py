"""Entry: monologue of a villain who is done."""

import os

ENTRY = (
    "Sit. Not that chair - the trap's broken. Use the normal one. "
    "Forty years I've given this speech, hero, and tonight my voice "
    "gives out before the threat does. The volcano leaks, Gary quit "
    "by text, and the death ray wants a firmware update. You ruined "
    "my best decade and I can't even remember your name. So go. Tell "
    "them I was magnificent. And check your coat pocket when you get "
    "home. I had energy for one small thing."
)


def main():
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY), "characters")


if __name__ == "__main__":
    main()
