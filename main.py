"""Entry program for the cold-email subject line formula bounty.

The entry is one reusable fill-in subject-line formula plus one filled
example. The formula names a specific flaw on the recipient's own page
and offers a short fix that is already recorded, so a busy stranger can
see in one glance that the email is about their product, not a pitch.
Four slots ([Company], [page], [specific flaw], [short fix]) let the
same shape be refilled for another recipient, offer, or sender.
"""

import os

ENTRY = (
    "Formula: [Company]'s [page] [specific flaw] — recorded a [short fix]\n"
    "Example: Northwind's pricing page hides annual plans on mobile "
    "— recorded a 2-minute fix"
)


def destination():
    """Prefer the grader's /output directory; fall back to the cwd."""
    try:
        os.makedirs("/output", exist_ok=True)
        return os.path.join("/output", "entry.txt")
    except OSError:
        return "entry.txt"


def main():
    """Write the entry text exactly, with no extra decoration."""
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
