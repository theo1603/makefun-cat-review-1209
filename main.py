"""One line: the review a cat would write about its human's life.

Candidates considered:

1. V1: "Three stars: he works all day for money, spends it on a
   phone he stares at instead of me, and still calls this
   providing." (121 chars) The review format and the disdain are
   right, but the phone gag is stock — any neglected partner could
   write it. Nothing in it could only be observed by a cat.

2. "Two stars: leaves at dawn, returns smelling of strangers and
   deadlines, opens the cheap tin, and expects gratitude for the
   roof." Specific and feline, but it is a list of complaints; the
   verdict on the human's actual life choices never quite lands.

3. "He bought a bigger home and filled it with closed doors; I
   have filed this review from the wrong side of all of them."
   A good image, but it judges the floor plan, not the career,
   hours, or money — and closed doors are a well-used cat trope.

Why V1 was revised: it needed an observation only a cat would
make, one that quietly indicts the whole routine. A cat measures
a home by its sun patch and a job by what arrives in the bowl.

Final line: the star rating opens the review, the sun patch
bookends the human's working day (gone before it arrives, back
after it leaves — the laugh that turns into worry), "working for
us" quotes the human's own justification back at him, and the
closing audit — neither money nor tuna — is exactly how a cat
would check whether the career is paying off. Every clause earns
its place and the sentence stops on the driest word.
"""

import os

LINE = (
    "Two stars: pays rent on a sunny flat, leaves before the sun "
    "patch arrives, returns after it's gone, and calls this "
    "working for us \u2014 I've seen neither money nor tuna."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
