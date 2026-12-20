#!/usr/bin/env python3
"""One Packet, One Genius Upgrade: one sentence, at most 180 characters.

Creative method: 12 divergent single-upgrade concepts from unrelated
cuisines/routines, scored (deliciousness, practicality, sensory vividness,
feasibility) out of 5 each. Deliciousness weighs double, per the judge brief.

 1 fried tomato paste (Italian soffritto)      5 5 5 5 -> best: umami, colour, sheen
 2 toasted dry noodle cake (roasted wheat)     4 5 4 4 -> runner-up: nutty, springy
 3 brown butter pour-over (French)             5 4 5 4
 4 caramelised kimchi fry (Korean)             5 3 5 4
 5 starchy-broth reduction (risottata)         4 5 4 5
 6 tempered egg-yolk emulsion (carbonara)      5 3 5 3
 7 sizzling garlic oil bloom (you po mian)     4 4 5 4
 8 white miso swirl off the boil (Japanese)    4 5 3 5
 9 peanut-butter noodle-water sauce (satay)    4 4 4 5
10 American cheese steamed under lid (diner)   4 5 3 5
11 kimchi-brine acid splash (pickling)         3 5 3 5
12 milk-cooked noodles (creamy soup hack)      3 4 3 4

Best two developed: (1) vs (2). Toasting is novel and free, but risks a
burnt note and adds no richness; frying tomato paste is a real chef move
that transforms colour, aroma, acidity and umami in 90 seconds with one
cheap pantry spoonful, so it wins on deliciousness first.
"""
import os
import sys

# Named fragments of the winning sentence.
ACTION = "Fry 1 tablespoon tomato paste in oil 90 seconds"
TRANSFORMATION = "until brick-red, jammy and sweet-smelling"
COMBINE = "then toss with hot noodles and seasoning"
PAYOFF = "for glossy, sweet-tart, deeply savoury strands"

# (name, deliciousness, practicality, vividness, feasibility)
CONCEPTS = [
    ("fried tomato paste", 5, 5, 5, 5),
    ("toasted noodle cake", 4, 5, 4, 4),
    ("brown butter", 5, 4, 5, 4),
    ("caramelised kimchi", 5, 3, 5, 4),
    ("starchy reduction", 4, 5, 4, 5),
    ("tempered egg yolk", 5, 3, 5, 3),
    ("sizzling garlic oil", 4, 4, 5, 4),
    ("white miso swirl", 4, 5, 3, 5),
    ("peanut sauce", 4, 4, 4, 5),
    ("steamed cheese slice", 4, 5, 3, 5),
    ("kimchi brine splash", 3, 5, 3, 5),
    ("milk-cooked noodles", 3, 4, 3, 4),
]


def score_concept(concept):
    """Weighted concept score: deliciousness counts double (judge brief)."""
    _, delicious, practical, vivid, feasible = concept
    return 2 * delicious + practical + vivid + feasible


def pick_winner(concepts=CONCEPTS):
    """Return the highest-scoring concept; ties keep list order."""
    return max(concepts, key=score_concept)


def assemble_sentence(action=ACTION, transformation=TRANSFORMATION,
                      combine=COMBINE, payoff=PAYOFF):
    """Join the four named fragments into the single entry sentence."""
    return f"{action} {transformation}, {combine} {payoff}."


def compose():
    winner = pick_winner()
    assert winner[0] == "fried tomato paste", winner
    sentence = assemble_sentence()
    # Gate checks: exactly one sentence, 1..180 characters, non-blank,
    # no line breaks, no doubled spaces, and no other sentence-ending
    # punctuation that would smuggle in a second sentence.
    assert 1 <= len(sentence) <= 180, len(sentence)
    assert sentence.count(".") == 1 and sentence.endswith(".")
    assert not any(mark in sentence for mark in ("!", "?", "\n", "\r"))
    assert "  " not in sentence
    assert sentence.strip() == sentence
    return sentence


def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    if len(sys.argv) > 1:
        out = sys.argv[1]
    sentence = compose()
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(sentence + "\n")
    print(f"{len(sentence)} chars: {sentence}")


if __name__ == "__main__":
    main()
