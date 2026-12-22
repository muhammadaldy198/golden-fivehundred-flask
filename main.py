# SPDX-License-Identifier: MIT
import os

# Golden Five-Hundred Decigram: 500g, 90.0g fragrance + 410g alcohol.
# Vanilla heaviest 15.0g, bergamot smallest 1.0g. Checkpoints 35.0/73.2/90.0.
RECIPE = (
    "Golden Five-Hundred Decigram, a J'adore-inspired perfume "
    "for one 500g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 410g perfumer's "
    "alcohol, base first: vanilla 15.0g, musk 10.0g, cedar 6.0g, "
    "blackberry 4.0g; scale checkpoint 35.0g, reweigh if it "
    "misses. Heart next: jasmine 10.8g, rose 9.0g, "
    "lily-of-the-valley 5.2g, tuberose 3.6g, freesia 3.0g, plum "
    "2.7g, orchid 2.2g, violet 1.7g; checkpoint 73.2g. Top last: "
    "pear 4.9g, magnolia 3.4g, melon 3.1g, peach 3.0g, mandarin "
    "1.4g, bergamot 1.0g, smallest because it shouts; checkpoint "
    "90.0g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
