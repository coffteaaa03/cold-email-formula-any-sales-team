#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send (make.fun entry).

Writes the frozen formula text to /output/entry.txt after validating it
against the bounty gate (1-1000 characters) and the formula's own QC
rules. Self-contained: no network, no secrets, no files outside the repo.
"""
import os
import sys

ENTRY_LINES = [
    "COLD EMAIL FORMULA — THE RECEIPT (any product)",
    "RULE: Fill brackets from one verifiable public source in <60 seconds. Empty/guessed = do not send.",
    "",
    "SUBJECTS (pick 1, max 38 characters):",
    "1) [Company]'s [page/feature] changed",
    "2) Saw [specific change] on [date]",
    "3) [Number] [users/orders] hit [problem]?",
    "",
    "OPENER: [Name], on [date] [Company] [specific public change: shipped/raised/announced X]. Teams then lose ~[hours/$/week] to [manual task we remove] — [role, e.g. ops lead Priya] pays it in overtime or churn.",
    "",
    "BODY: [Product] fixes that step: [one-line mechanism]. [Similar team] cut [before] to [after] in [days].",
    "",
    'CTA (one ask): Reply "show" and I will send the 3-line breakdown for [Company]. No call needed.',
    "",
    'FOLLOW-UP (day 4): [Name] — closing the loop. Already handled? Reply "handled" and I stop. If not, the [hours/$/week] keeps running; want the breakdown?',
    "",
    "QC: Subject <38 chars; one CTA; stop after follow-up. Unverified signal = subject 3 with a real number, or skip.",
]

ENTRY = "\n".join(ENTRY_LINES)

GATE_MIN = 1
GATE_MAX = 1000


def validate_entry(text: str) -> list[str]:
    """Return gate/QC violations; empty list means the entry may ship."""
    errors = []
    if not GATE_MIN <= len(text) <= GATE_MAX:
        errors.append(f"length {len(text)} outside gate {GATE_MIN}-{GATE_MAX}")
    for marker in ("SUBJECTS", "OPENER:", "BODY:", "CTA (one ask):",
                   "FOLLOW-UP (day 4):", "QC:"):
        if marker not in text:
            errors.append(f"missing section {marker}")
    if text.count('Reply "show"') != 1:
        errors.append("exactly one reply-word CTA required")
    if "max 38 characters" not in text or "<38 chars" not in text:
        errors.append("subject length rule (38 chars) must be stated twice")
    if "day 4" not in text:
        errors.append("follow-up day must be stated")
    return errors


def write_entry(text: str, path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> int:
    errors = validate_entry(ENTRY)
    if errors:
        for error in errors:
            print(f"entry invalid: {error}", file=sys.stderr)
        return 1
    write_entry(ENTRY)
    print(f"wrote {len(ENTRY)}-character entry to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
