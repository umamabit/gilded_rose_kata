# Characterization tests for Gilded Rose
# Member 4 - Abdul Rehman (Testing Lead)
# Issue #3 - Write characterization tests
#
# These tests capture what the CURRENT code does, before any refactoring.
# They do not test what the code SHOULD do, only what it DOES do now.
# If a refactoring changes any of these results, the refactoring broke
# something and must be fixed.
#
# How to run:  python -m pytest test_characterization.py -v
# Note: test_gilded_rose.py has one placeholder test, test_foo,
# which is supposed to fail. That is not part of this file.

from gilded_rose import Item, GildedRose


# Small helper: make one item, run one day, give the item back.
def update_one(name, sell_in, quality):
    item = Item(name, sell_in, quality)
    shop = GildedRose([item])
    shop.update_quality()
    return item


# ---------------- Normal items ----------------

def test_normal_item_quality_decreases_by_1_before_sell_by():
    # Normal item, 10 days left, quality 20 -> quality 19 after one day.
    item = update_one("Normal Item", 10, 20)
    assert item.quality == 19


def test_normal_item_quality_decreases_by_2_on_sell_by_day():
    # Sell_in is 0, so today is the sell-by day. Quality drops by 2.
    item = update_one("Normal Item", 0, 20)
    assert item.quality == 18


def test_normal_item_quality_decreases_by_2_after_sell_by():
    # Sell_in is already -1. Quality drops by 2.
    item = update_one("Normal Item", -1, 20)
    assert item.quality == 18


def test_normal_item_quality_never_goes_below_0():
    # Quality is already 0, so it cannot go lower.
    item = update_one("Normal Item", 10, 0)
    assert item.quality == 0


def test_normal_item_quality_never_goes_below_0_after_sell_by():
    # Quality is 1 and sell_in is 0, so it would drop by 2.
    # It stops at 0 instead of going to -1.
    item = update_one("Normal Item", 0, 1)
    assert item.quality == 0


def test_normal_item_sell_in_decreases_by_1():
    # Every normal item loses one day of sell_in each day.
    item = update_one("Normal Item", 10, 20)
    assert item.sell_in == 9


# ---------------- Aged Brie ----------------

def test_aged_brie_quality_increases_by_1_before_sell_by():
    # Aged Brie gets better with age. Quality 20 -> 21.
    item = update_one("Aged Brie", 10, 20)
    assert item.quality == 21


def test_aged_brie_quality_increases_by_2_on_sell_by_day():
    # Sell_in is 0, so quality increases by 2.
    item = update_one("Aged Brie", 0, 20)
    assert item.quality == 22


def test_aged_brie_quality_increases_by_2_after_sell_by():
    # Sell_in is already -1. Quality increases by 2.
    item = update_one("Aged Brie", -1, 20)
    assert item.quality == 22


def test_aged_brie_quality_never_goes_above_50():
    # Quality is already 50, the maximum. It does not go higher.
    item = update_one("Aged Brie", 10, 50)
    assert item.quality == 50


def test_aged_brie_quality_stops_at_50_after_sell_by():
    # Quality is 49 and sell_in is 0, so it would increase by 2.
    # It stops at 50 instead of going to 51.
    item = update_one("Aged Brie", 0, 49)
    assert item.quality == 50


# ---------------- Backstage passes ----------------

def test_backstage_quality_increases_by_1_when_more_than_10_days_left():
    # Sell_in is 11, more than 10 days left. Quality 20 -> 21.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 11, 20)
    assert item.quality == 21


def test_backstage_quality_increases_by_2_when_10_days_left():
    # Sell_in is 10, so quality increases by 2.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 10, 20)
    assert item.quality == 22


def test_backstage_quality_increases_by_2_when_6_days_left():
    # Sell_in is 6, still more than 5 days left. Quality increases by 2.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 6, 20)
    assert item.quality == 22


def test_backstage_quality_increases_by_3_when_5_days_left():
    # Sell_in is 5, so quality increases by 3.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 5, 20)
    assert item.quality == 23


def test_backstage_quality_drops_to_0_after_concert_on_sell_by_day():
    # Sell_in is 0, the concert is today. Quality drops to 0.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 0, 20)
    assert item.quality == 0


def test_backstage_quality_drops_to_0_after_concert():
    # Sell_in is already -1, the concert is over. Quality drops to 0.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", -1, 20)
    assert item.quality == 0


def test_backstage_quality_never_goes_above_50():
    # Quality is already 50, the maximum. It does not go higher.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 5, 50)
    assert item.quality == 50


def test_backstage_quality_stops_at_50_when_5_days_left():
    # Quality is 49 and sell_in is 5, so it would increase by 3.
    # It stops at 50 instead of going to 52.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 5, 49)
    assert item.quality == 50


def test_backstage_sell_in_decreases_by_1_before_concert():
    # Sell_in goes down by 1 each day before the concert.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 11, 20)
    assert item.sell_in == 10


# ---------------- Sulfuras ----------------

def test_sulfuras_quality_never_changes():
    # Sulfuras is legendary. Quality stays at 80.
    item = update_one("Sulfuras, Hand of Ragnaros", 10, 80)
    assert item.quality == 80


def test_sulfuras_sell_in_never_changes():
    # Sulfuras never has to be sold. Sell_in stays the same.
    item = update_one("Sulfuras, Hand of Ragnaros", 10, 80)
    assert item.sell_in == 10


def test_sulfuras_never_changes_after_sell_by():
    # Even with sell_in 0, Sulfuras does not change at all.
    item = update_one("Sulfuras, Hand of Ragnaros", 0, 80)
    assert item.quality == 80
    assert item.sell_in == 0


# ---------------- All items together ----------------

def test_all_item_types_update_together_in_one_day():
    # One day updates every item in the shop at the same time.
    items = [
        Item("Normal Item", 10, 10),
        Item("Aged Brie", 10, 10),
        Item("Backstage passes to a TAFKAL80ETC concert", 10, 10),
        Item("Sulfuras, Hand of Ragnaros", 10, 80),
    ]
    shop = GildedRose(items)
    shop.update_quality()

    # Normal item: quality -1, sell_in -1.
    assert items[0].quality == 9
    assert items[0].sell_in == 9
    # Aged Brie: quality +1, sell_in -1.
    assert items[1].quality == 11
    assert items[1].sell_in == 9
    # Backstage pass, 10 days left: quality +2, sell_in -1.
    assert items[2].quality == 12
    assert items[2].sell_in == 9
    # Sulfuras: nothing changes.
    assert items[3].quality == 80
    assert items[3].sell_in == 10


# ---------------- Extra boundary cases ----------------
def test_aged_brie_sell_in_decreases_by_1():
    # Aged Brie also loses one day of sell_in each day.
    item = update_one("Aged Brie", 10, 20)
    assert item.sell_in == 9


def test_aged_brie_quality_increases_from_0():
    # Aged Brie starts at quality 0, so it can still go up.
    item = update_one("Aged Brie", 10, 0)
    assert item.quality == 1


def test_backstage_sell_in_decreases_by_1_after_concert():
    # Even after the concert, sell_in keeps going down by 1.
    item = update_one("Backstage passes to a TAFKAL80ETC concert", 0, 20)
    assert item.sell_in == -1
    assert item.quality == 0


def test_normal_item_over_two_days_crossing_sell_by():
    # Sell_in 1, quality 20: day 1 drops by 1 (19), day 2 drops by 2 (17).
    item = Item("Normal Item", 1, 20)
    shop = GildedRose([item])
    shop.update_quality()
    shop.update_quality()
    assert item.sell_in == -1
    assert item.quality == 17


def test_aged_brie_over_two_days_crossing_sell_by():
    # Sell_in 1, quality 20: day 1 rises by 1 (21), day 2 rises by 2 (23).
    item = Item("Aged Brie", 1, 20)
    shop = GildedRose([item])
    shop.update_quality()
    shop.update_quality()
    assert item.sell_in == -1
    assert item.quality == 23


def test_sulfuras_never_changes_with_negative_sell_in():
    # Even long past its sell_in, Sulfuras does not change at all.
    item = update_one("Sulfuras, Hand of Ragnaros", -5, 80)
    assert item.quality == 80
    assert item.sell_in == -5
