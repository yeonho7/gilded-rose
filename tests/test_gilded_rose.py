import pytest
from gilded_rose import Item, GildedRose


def update(items):
    GildedRose(items).update_quality()
    return items


class TestItem:
    def test_repr(self):
        assert repr(Item("Normal Item", 5, 10)) == "Normal Item, 5, 10"


class TestNormalItem:
    def test_quality_decreases_by_1_before_sell_date(self):
        item = update([Item("Normal Item", 5, 10)])[0]
        assert item.sell_in == 4
        assert item.quality == 9

    def test_quality_does_not_go_below_zero(self):
        item = update([Item("Normal Item", 5, 0)])[0]
        assert item.sell_in == 4
        assert item.quality == 0

    def test_quality_degrades_twice_after_sell_date(self):
        item = update([Item("Normal Item", 0, 10)])[0]
        assert item.sell_in == -1
        assert item.quality == 8

    def test_quality_does_not_go_below_zero_after_sell_date(self):
        item = update([Item("Normal Item", 0, 1)])[0]
        assert item.sell_in == -1
        assert item.quality == 0


class TestSulfuras:
    def test_sell_in_and_quality_never_change(self):
        item = update([Item("Sulfuras, Hand of Ragnaros", 10, 80)])[0]
        assert item.sell_in == 10
        assert item.quality == 80

    def test_quality_unchanged_when_past_sell_date(self):
        item = update([Item("Sulfuras, Hand of Ragnaros", -1, 80)])[0]
        assert item.sell_in == -1
        assert item.quality == 80


class TestAgedBrie:
    def test_quality_increases_by_1_before_sell_date(self):
        item = update([Item("Aged Brie", 5, 20)])[0]
        assert item.sell_in == 4
        assert item.quality == 21

    def test_quality_capped_at_50(self):
        item = update([Item("Aged Brie", 5, 50)])[0]
        assert item.sell_in == 4
        assert item.quality == 50

    def test_quality_increases_by_2_after_sell_date(self):
        item = update([Item("Aged Brie", 0, 20)])[0]
        assert item.sell_in == -1
        assert item.quality == 22

    def test_quality_capped_at_50_after_sell_date(self):
        item = update([Item("Aged Brie", 0, 50)])[0]
        assert item.sell_in == -1
        assert item.quality == 50


class TestBackstagePasses:
    NAME = "Backstage passes to a TAFKAL80ETC concert"

    def test_quality_increases_by_1_when_more_than_10_days_left(self):
        item = update([Item(self.NAME, 15, 20)])[0]
        assert item.sell_in == 14
        assert item.quality == 21

    def test_quality_capped_at_50_when_far_from_concert(self):
        item = update([Item(self.NAME, 15, 50)])[0]
        assert item.sell_in == 14
        assert item.quality == 50

    def test_quality_increases_by_2_when_10_days_or_less(self):
        item = update([Item(self.NAME, 10, 20)])[0]
        assert item.sell_in == 9
        assert item.quality == 22

    def test_quality_increases_by_3_when_5_days_or_less(self):
        item = update([Item(self.NAME, 5, 20)])[0]
        assert item.sell_in == 4
        assert item.quality == 23

    def test_quality_capped_at_50_near_concert(self):
        item = update([Item(self.NAME, 5, 49)])[0]
        assert item.sell_in == 4
        assert item.quality == 50

    def test_quality_drops_to_zero_after_concert(self):
        item = update([Item(self.NAME, 0, 20)])[0]
        assert item.sell_in == -1
        assert item.quality == 0
