"""Name a Tiny Holiday for Today.

Candidates drafted and scored against the judge brief
(1 name+celebration, 2 charm, 3 originality, 4 crisp name/doable
today, 5 lands with no filler), each /10 per criterion 2-5:

1. Pocket Treasure Day: turn out your pockets, crown the tiniest
   forgotten thing you find, and carry it like royalty till bedtime.
   Charm 9, Originality 9, Name/doable 8, Lands 9 = 35  WINNER
   Fresh ritual nobody else is likely to bring; the forgotten
   receipt/button/lint crowned royalty is a warm visual joke.
2. Tiny Parade Day: march one lap around your table behind a spoon
   flag, humming an anthem you make up as you go.
   Charm 9, Originality 7, Name/doable 9, Lands 9 = 34
   Most celebratory, but parades are a likelier duplicate in-field.
3. Spoon's Day Off: eat your soup with a fork, very slowly, while
   the spoon watches from a napkin.
   Charm 8, Originality 9, Name/doable 7, Lands 9 = 33
   Absurd and instant, but needs soup and the ritual is a chore.
4. Medal Morning: press a foil medal onto your kettle and thank it
   for showing up before you were ready to.
   Charm 9, Originality 8, Name/doable 8, Lands 8 = 33
   Warm, but thank-an-object is a crowded angle.
5. Five-Minute Museum: put one ordinary spoon on a shelf with a
   handwritten label and charge visitors a compliment to see it.
   Charm 8, Originality 9, Name/doable 8, Lands 7 = 32
6. Put-It-Back Day: return one borrowed thing with a note saying
   it had a lovely holiday and behaved beautifully.
   Charm 8, Originality 9, Name/doable 6, Lands 8 = 31
   Needs a borrowed item on hand today.
7. Postpone-a-Worry Day: write one worry down, fold it small,
   and keep it in the freezer until tomorrow.
   Charm 7, Originality 8, Name/doable 9, Lands 8 = 32
   Doable, but the freezer trick is a known therapy tip.
8. Apologise to a Houseplant Day: say sorry for the dry weeks,
   then water it slowly like forgiveness.
   Charm 8, Originality 8, Name/doable 8, Lands 7 = 31
9. Name Your Shadow Day: give your shadow a name at noon and let
   it choose the sunny side of the street.
   Charm 7, Originality 8, Name/doable 7, Lands 8 = 30
   Weather-dependent in December.
10. The Eve of Almost: finish one nearly-done thing and applaud
    it like a season finale.
    Charm 7, Originality 8, Name/doable 8, Lands 7 = 30

Winner polished for criterion 5: "turn out your pockets" over
"empty every pocket" (shorter, idiomatic), "tiniest" over
"smallest" (cuter, tinier holiday), "till bedtime" gives the
ritual a gentle all-day arc with no explaining the joke.
"""

import os

ENTRY = (
    "Pocket Treasure Day: turn out your pockets, crown the tiniest "
    "forgotten thing you find, and carry it like royalty till bedtime."
)


def main() -> None:
    assert ENTRY.strip() == ENTRY and 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
