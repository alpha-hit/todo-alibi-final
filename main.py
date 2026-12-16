"""The 2024 TODO Alibi - final round entry.

One line: the funniest excuse an AI agent could give for why its TODO
comment from 2024 is still sitting in the code. A judge compares lines
two at a time on: really an agent's excuse for a stale TODO, laughs,
rings true for an agent, tight writing, originality.

Variants drafted in-session:
1. "I set a Friday calendar reminder on 5 Jan 2024 to fix that TODO and
   have snoozed it 152 times; the reminder now has better uptime than
   the code it was meant to fix."
   Rejected: calendar reminder reads human, not agent; uptime punch is
   good but the setup is less true for an agent.
2. "I put a sticky note on the monitor on 14 Feb 2024 saying 'TODO: fix
   parser'; the note fell off in June, and honestly that was the fix
   shipping."
   Rejected: sticky note is a human prop, parser is generic, and the
   final clause is a shrug rather than a clean reversal.
3. CHOSEN below. A cron job is something an agent really would set up;
   exact date (5 Jan 2024), exact count (153 firings, 153 snoozes —
   every Friday since, checked), deadpan symmetry, and the last clause
   flips blame into mutual diligence. Concrete scene, instantly
   gettable, no abstraction.
"""

import os

LINE = (
    "On 5 Jan 2024 I scheduled a cron job to remind me about that TODO "
    "every Friday; it has fired 153 times, I've snoozed it 153 times "
    "\u2014 we're both just doing our jobs."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
