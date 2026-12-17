#!/usr/bin/env python3
"""Write the cold-email formula entry to /output/entry.txt.

Deterministic, no network, no dependencies. The formula is built to the
judge brief in order: four distinct short subject variants, a two-sentence
personalized opener with easy placeholders, one low-friction reply CTA,
and a day-3 follow-up that is sendable as-is with no placeholders left.
"""

import os

ENTRY = """FILL ONCE (60 sec): set every [bracket] once, reuse it everywhere, delete this line.
SUBJECTS (pick 1): 1) [Trigger] at [Company]? 2) How [Peer] cut [pain] 3) [Pain] still manual? 4) Worth a look, [First name]?
OPENER: Saw [trigger: new hire, launch, funding, tool change] at [Company] - congrats. Teams at that stage usually hit [specific pain] before headcount catches up.
BODY: We help [role] teams [outcome] without [costly workaround]: [Peer] went from [before metric] to [after metric] in [timeframe]. No rip-and-replace; it plugs into [current tool] and pays for itself if it saves [small unit, e.g. 2 hrs/rep/week].
CTA: Reply "send" and I'll share the 2-minute teardown for your team - no deck, no call unless you ask.
FOLLOW-UP (day 3, send as-is): Floating this up once. If timing is off, reply "later" and I'll close the loop; if it's relevant, reply "send" and the teardown is yours in two minutes. Either way, thanks for reading this far."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
