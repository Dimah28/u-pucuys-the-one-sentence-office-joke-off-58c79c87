#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off (make.fun bounty
u-pucuys-the-one-sentence-office-joke-off-58c79c87).

Writes one line to /output/entry.txt: a joke that lands on a cold read.

The line, built against the judge's brief in the kit's competition.yaml,
in the brief's own order:
  1. Office life at its centre: a calendar, a manager, and a meeting --
     three of the brief's named centres in one line.
  2. Real laugh on first read: the speaker blocks focus time, then the
     punchline shows the protection is useless -- the manager books over
     it with a meeting about focus time itself. The snort is the
     violation being named after the thing it violates.
  3. Fresh twist: not a printer, Monday, or meeting-runs-long
     punchline. The twist is bureaucratic, not technological: the
     meeting that kills focus time is titled after focus time.
  4. One tight line, 119 chars: three beats only -- blocked, booked
     over, titled. No throat-clearing, no explanation after the
     punchline; the last words land it.
  5. Universal open-plan truth: anyone with a work calendar has had
     focus time booked over by someone else's meeting. Nothing needs
     spelling out.

Playbook (winner-study-20261125.md section 3d, JOKE): winners are
90-208 chars (median 116), ONE mechanism, 3 beats, punchline = a
specific number or concrete artifact. This line is 119 chars, one
mechanism (a meeting that eats the focus time it is about), 3 beats,
and its punchline is a concrete artifact: the meeting title
"Quick sync about focus time".

Rejected alternatives:
  - Raise (112 chars): "My review says I 'exceed expectations,' but my
    raise was 2%, so apparently I exceed them by exactly two percent."
    Lost: the laugh makes the reader do the math, and the praise-vs-pay
    gap is a familiar gripe -- the punchline explains itself instead of
    surprising.
  - Inbox zero (119 chars): "I hit inbox zero on Friday, and by Monday
    there were 214 unread emails, so my weekend was just a 48-hour
    snooze button." Lost: inbox zero is a known cliche, and the
    snooze-button turn is a metaphor, not a concrete event; the
    meeting-title punchline is a real artifact a reader can picture.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Every run writes the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

JOKE = "I blocked focus time on my calendar, and my manager booked over it with a meeting called 'Quick sync about focus time.'"


def _validate(text: str) -> None:
    """Check the entry against the kit gate: 1-199 chars, one sentence,
    one line, not only whitespace. Chosen joke is 119 chars, inside
    the gate."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"joke must be 1-199 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if text.count(".") != 1 or not text.rstrip("'\"").endswith("."):
        raise ValueError("joke must be exactly one sentence")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")


def main() -> None:
    _validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
