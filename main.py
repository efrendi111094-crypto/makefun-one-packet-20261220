#!/usr/bin/env python3
"""One packet, one genius upgrade: a single sentence, at most 180 characters.

The winning idea is a technique, not a shopping list: whisk the egg yolk
with the seasoning packet and hot noodle water (the carbonara trick) so the
broth becomes a glossy sauce that coats every strand. A spoon of chili crisp
adds the fiery, crunchy top note. Cheap, one bowl, no extra pan.

Candidates are scored below on the brief's own axes -- deliciousness,
practicality for a home cook, vivid sensory detail -- and the best valid
sentence is written to /output/entry.txt.
"""
import os

CANDIDATES = [
    # (sentence, delicious, practical, vivid)
    ("Whisk an egg yolk with the seasoning, hot noodle water and a spoon of "
     "chili crisp into a glossy sauce, then toss the noodles through it until "
     "every strand is fiery, rich and silky.", 10, 9, 10),
    ("Drop a soft egg into the boiling noodles so its jammy yolk melts into "
     "the spicy broth and turns every slurp rich and golden.", 8, 10, 7),
    ("Fry the seasoning paste in sesame oil with garlic until it sizzles and "
     "smells toasty, then pour the broth over it for a deep, smoky bowl.", 8, 8, 8),
    ("Stir a spoonful of peanut butter and chili oil into the hot broth until "
     "it turns creamy, nutty and fiery like a quick dan dan sauce.", 8, 9, 8),
    ("Finish the bowl with a knob of butter and a squeeze of lime so the "
     "broth tastes bright, rich and almost like a restaurant ramen.", 7, 9, 7),
]

LIMIT = 180


def valid(sentence):
    """One sentence, English, within the character gate."""
    if not (1 <= len(sentence) <= LIMIT):
        return False
    if sentence.count(".") != 1 or not sentence.endswith("."):
        return False
    return all(ord(ch) < 128 for ch in sentence)


def score(candidate):
    sentence, delicious, practical, vivid = candidate
    if not valid(sentence):
        return -1
    # Deliciousness first, then practicality, then vivid detail; a small
    # bonus for using the space well without padding.
    return delicious * 100 + practical * 10 + vivid + len(sentence) / 1000


def best_sentence():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    assert valid(winner), winner
    return winner


def main():
    sentence = best_sentence()
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(sentence)
    print(f"wrote {out} {len(sentence)} chars")
    print(sentence)


if __name__ == "__main__":
    main()
