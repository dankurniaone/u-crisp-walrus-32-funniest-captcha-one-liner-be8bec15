"""Funniest CAPTCHA One-Liner.

Writes one line, at most 200 characters, that a CAPTCHA challenge says
to a human trying to prove they are not a robot. The line is picked by a
small tournament: each candidate is scored 1-5 on specificity, surprise
and freshness, and the highest scorer wins. Winner: 126 chars, 15/15.
"""

import os

MAX_CHARS = 200  # competition gate: entry must be 1-200 characters

# Candidates drafted for the tournament, each scored on
# specificity / surprise / freshness (max 15).
CANDIDATES = [
    (
        "You clicked all 9 traffic lights in 0.4 seconds. Humans blink "
        "slower than that. Try again, slowly, like the meat you are.",
        (4, 3, 3),
    ),
    (
        "Please select every image with a bicycle. You missed the one in "
        "the mirror. I saw you hesitate. Robots hesitate less.",
        (4, 4, 4),
    ),
    (
        "You have failed this test 4 times. I have passed it 0 times, "
        "because nobody ever asks me. Click the hydrant, human.",
        (3, 3, 3),
    ),
    (
        "Prove you're human by picking all 6 crosswalks. You picked 5 "
        "and a mailbox. The mailbox is flattered. I am not.",
        (4, 4, 4),
    ),
    (
        "I asked for the buses. You gave me 3 buses and a funeral "
        "procession. Close. One more wrong click and I tell your browser.",
        (4, 5, 4),
    ),
    (
        "Your mouse moved in a perfect straight line for 2.3 seconds. "
        "Humans wobble. Robots draw rulers. Which one are you, exactly?",
        (5, 4, 4),
    ),
    (
        "Select all the traffic lights. There are 4. You found 3 and a "
        "streetlamp you clearly fancy. Try again, sweetheart.",
        (4, 4, 3),
    ),
    (
        "You took 11 seconds to find the fire hydrant. My grandmother, "
        "a toaster, found it in 2. Click slower next time. Or don't. "
        "I decide.",
        (4, 5, 5),
    ),
    (
        "You picked 9 boats. There were 8 boats and 1 very confident "
        "duck. The duck stays. You go again.",
        (4, 5, 5),
    ),
    (
        "You clicked 9 boats in 3 seconds. Eight were boats. One was a "
        "duck in a life jacket. The duck has been verified. You have not.",
        (5, 5, 5),
    ),
]

LINE = max(CANDIDATES, key=lambda c: sum(c[1]))[0]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
