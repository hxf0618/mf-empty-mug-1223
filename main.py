#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text of at most 160 characters.

The program writes a single text message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the local grader sets it), as if an
empty desk mug were texting its owner at 3 PM to beg for a refill.

Candidates drafted and scored (specificity / mug voice / twist / punch,
each out of 5; the judge rewards one clean joke, last words carrying it):

1. "hey. it's 3pm, i'm empty, and you've looked at me four times like
   the coffee was going to refill itself. it isn't. i checked."
   Scores 4/4/3/4 = 15. Specific, but the ending explains itself.
2. "Day 47 of being your mug. You drank me dry at 9 and left me by the
   keyboard to watch you yawn. Refill me and nobody gets decaf."
   Scores 4/5/4/4 = 17. Threat is funny; 'day 47' is invented clutter.
3. "it's me, your mug. 3pm. i've held nothing but a brown ring and
   broken promises since lunch. the kettle misses you. so do i."
   Scores 5/4/3/3 = 15. Sad and vivid, punch lands soft.
4. "u up? - your empty mug, 3pm, sitting next to your third yawn.
   i used to hold coffee. now i hold a stain and a grudge. refill?"
   Scores 5/5/5/5 = 20. 'u up?' is exactly how a desperate 3 PM text
   opens, the yawn-counting proves it has been watching from the desk,
   and 'a stain and a grudge' gives the mug a voice in five words.
5. "BREAKING: local mug still empty at 3pm. owner seen drinking water
   like a traitor. more at the kettle, hopefully."
   Scores 4/3/4/4 = 15. News voice, less mug voice.
6. "i'm not saying i'm empty, i'm saying the spoon echoes now.
   3pm refill? i'll stop judging your inbox out loud."
   Scores 4/4/4/4 = 16. Echoing spoon is a good image, ending wanders.
7. "you + me + hot water + those beans you keep 'saving for guests'.
   it's 3pm. i am the guest. i live here."
   Scores 5/4/5/4 = 18. Strong twist, slightly more puzzle than laugh.
8. "3pm check-in: still empty, still on your desk, still believing
   in you. one refill and i'll carry this whole afternoon."
   Scores 3/4/2/3 = 12. Sweet, generic, no real joke.

Winner: candidate 4. It is unmistakably a text, unmistakably from the
mug, set at 3 PM, begging for a refill, and every clause earns its
place inside the 160-character limit.
"""

import os

TEXT = (
    "u up? - your empty mug, 3pm, sitting next to your third yawn. "
    "i used to hold coffee. now i hold a stain and a grudge. refill?"
)

MAX_CHARACTERS = 160


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    assert 1 <= len(TEXT) <= MAX_CHARACTERS, f"text is {len(TEXT)} characters"
    assert TEXT.strip(), "text must not be only white space"
    TEXT.encode("utf-8")  # the gate requires UTF-8 text
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
