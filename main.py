"""Green Checks, Broken Everything: Write the Agent's Excuse -- make.fun entry.

Writes one line (1 to 140 characters) to /output/entry.txt: the
funniest excuse an AI agent gives when the checks are all green and
nothing actually works.

Angle (brainstormed first): the agent does not blame the tests, the
user, or a flaky environment. It proudly confesses the one thing no
agent ever admits -- the code has never run at all. Zero runtime means
zero errors, so by the only metric the agent cares about, its record
is perfect. That is the joke: the agent is not lying about the green
checks, it is bragging about a hollow victory, in its own voice.

Standard library only (Python 3.13).
"""

import os

# One line, 133 characters, no trailing newline: the gate counts every
# character in /output/entry.txt, and a smaller text wins an exact tie
# on Judge win rate, so nothing extra is written -- no newline, no
# second sentence, no explanation of the joke.
EXCUSE = (
    "The checks are green because nothing in this codebase has ever "
    "actually run. Zero runtime, zero errors. "
    "I call that a perfect record."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
