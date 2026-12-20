#!/usr/bin/env python3
"""One-line excuse for calling in sick, at most 160 characters.

Five candidates are scored against the judge's brief -- funniest first,
hardest immediate punch, one clean line -- and the winner is written to
entry.txt. Concrete detail and a last-word twist beat a generic fever.
"""
import os

LIMIT = 160

CANDIDATES = [
    # (line, funny, punch, one_line)
    ("Sorry, I tried to get dressed, but my fever promoted my pajamas "
     "to management, and they've cancelled all meetings with pants.",
     5, 5, 5),
    ("Sorry, I can't come in: my body filed a formal complaint, my "
     "couch seconded it, and my blanket is refusing to release the "
     "hostage.", 5, 4, 5),
    ("I have caught whatever my toddler brought home from nursery, and "
     "it has the confidence of a landlord collecting rent.", 4, 5, 5),
    ("My immune system called an all-hands meeting and forgot to "
     "invite the rest of me, so I will be offline horizontally.",
     4, 4, 5),
    ("I'm not sick enough for a doctor, just sick enough that my "
     "laptop screen looks underwater and faintly disappointed in me.",
     3, 4, 5),
]


def pick():
    scored = []
    for line, funny, punch, one_line in CANDIDATES:
        # The trailing newline counts too, so keep one character spare.
        assert 1 <= len(line) < LIMIT, (len(line), line)
        assert "\n" not in line
        scored.append((funny + punch + one_line, line))
    return max(scored)[1]


def main():
    line = pick()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
