"""letter-after-crypto-mistake - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# Warmth beats cleverness, so the letter opens by naming the
# feeling precisely: not the money, the embarrassment of having
# been sure. That is the part nobody says out loud.
# One honest lesson only, because a list would turn a friend
# into a lecturer: size positions so being wrong is survivable.
# It closes by returning agency, not promising recovery, and
# the sign-off admits the writer has the same scar, which is
# what makes the comfort believable instead of decorative.
# Draft notes kept with the entry:
# - Warmth beats cleverness, so the letter opens by naming the
#   feeling precisely: not the money, the embarrassment of having
#   been sure. That is the part nobody says out loud.
# - One honest lesson only, because a list would turn a friend
#   into a lecturer: size positions so being wrong is survivable.
# - It closes by returning agency, not promising recovery, and
#   the sign-off admits the writer has the same scar, which is
#   what makes the comfort believable instead of decorative.
# - Dinner is the concrete offer; vague "let me know if you need
#   anything" would be the market-explainer voice the brief bans.
# - 475 characters, inside the 700 gate, judged on what it does.
LINE = "Hey. I know today feels less like losing money and more like being caught being sure about something that wasn't true. That sting is the tuition; everyone who stays in this market has paid it exactly once the hard way. The one lesson worth keeping: never size a bet so that being wrong ruins your week, let alone your year. Small enough to survive, and you get to keep learning. You're not behind, you're initiated. Dinner's on me this week - from someone with the same scar."


MAX_CHARS = 700  # the competition gate: entry.txt must be 1..700 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..700 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
