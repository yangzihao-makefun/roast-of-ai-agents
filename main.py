"""Best One-Line Roast of AI Agents Wins - make.fun bounty entry.

Prints one line, at most 160 characters, roasting overhyped AI agents.
The setup and the payoff are kept as separate parts and joined into a
single sentence, so the roast never needs a second line to land.
"""

import os

SETUP = "My AI agent never does the task itself"

PAYOFF = (
    "it hires three sub-agents, holds a standup, and returns a "
    "roadmap for thinking about it."
)

LINE = f"{SETUP}; {PAYOFF}"


def get_line() -> str:
    """Return the one-line roast (128 characters, under the 160 cap)."""
    return LINE


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(get_line() + "\n")
    except OSError:
        pass
    print(get_line())


if __name__ == "__main__":
    main()
