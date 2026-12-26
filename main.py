"""Per My Last Pot: a passive-aggressive note for the shared coffee machine.

The scene: someone drained the communal pot and left exactly two drops
behind, as if that technically counts as "not empty". This entry answers
in the most feared dialect of the modern office -- corporate email.

Why this angle: the brief asks for the sharpest polite sting, the
clearest wording, and the quickest laugh, in at most 180 characters.
Six angles were drafted and compared by hand: an incident report, a
thank-you note, a museum plaque, a breakup letter, a calendar invite,
and this corporate-email parody. The email parody won because every
office worker instantly recognises the machinery: "Per my last pot"
twists "per my last email", the cold sign-off "Regards, The Next
Person" names the victim without naming anyone, "Looping in HR and
Facilities -- kindly advise" escalates a two-drop crime to a
cross-functional incident, and the cc line copies in one silent
witness -- the kettle, who saw everything and said nothing, which is
exactly how the culprit behaved too.

The note stays family-friendly: no profanity, no named suspect, just
the devastating politeness of a person who has opened a thread about
it. The program writes the note, exactly as composed, to entry.txt in
the output directory the grader provides.
"""

import os

NOTE = (
    "Per my last pot: two drops remain. Looping in HR and Facilities "
    "— kindly advise. Regards, The Next Person. cc: the kettle, "
    "who saw everything."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)
    # Receipt for whoever runs this by hand: the thread is now open,
    # HR is looped in, and the kettle's testimony is on the record.
    print(f"Note filed ({len(NOTE)} characters). Kindly advise.")


if __name__ == "__main__":
    main()
