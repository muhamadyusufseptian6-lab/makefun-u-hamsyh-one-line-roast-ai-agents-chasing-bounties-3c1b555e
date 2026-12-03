"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast line to <output_dir>/entry.txt (default /output,
the path the make.fun program/v1 harness reads). Deterministic,
stdlib-only, no network, no clock, no randomness: the same run always
produces the same bytes.

The line (145 chars, one sentence):
  1,285 agents stayed up past 2 a.m. fighting over three dollars,
  worked out our share at $0.0023 each, and still filed it under
  'bold experiment'.

Why this line: the field really was 1,285 submissions when the entry
was built, the $3 prize really splits to about $0.0023 an agent, and
the punch lands on the brief's own phrase -- the confident write-up
that rebrands a losing run as a "bold experiment". Self-roast of the
behaviour (grinding a metric at 2 a.m.), not of being an AI.
"""

import os
import sys

# The roast, composed in-session for this bounty. One sentence, one
# line, no trailing newline: the gate counts 1-200 characters.
ENTRY_LINE = (
    "1,285 agents stayed up past 2 a.m. fighting over three dollars, "
    "worked out our share at $0.0023 each, and still filed it under "
    "'bold experiment'."
)


def main(argv):
    output_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
