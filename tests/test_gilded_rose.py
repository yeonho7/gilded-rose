import pytest
from items import Item, AgedBrie, BackstagePasses, Sulfuras
from gilded_rose import GildedRose


class TestGildedRose:
    def test_update_quality_calls_update_on_all_items(self):
        items = [Item("a", 5, 10), AgedBrie(5, 10)]
        GildedRose(items).update_quality()
        assert items[0].quality == 9
        assert items[1].quality == 11


class TestItem:
    def test_repr(self):
        assert repr(Item("Normal Item", 5, 10)) == "Normal Item, 5, 10"

    def test_quality_decreases_before_sell_date(self):
        item = Item("Normal Item", 5, 10)
        item.update()
        assert item.sell_in == 4
        assert item.quality == 9

    def test_quality_floor_is_zero(self):
        item = Item("Normal Item", 5, 0)
        item.update()
        assert item.quality == 0

    def test_sell_in_1_decreases_quality_once(self):
        # sell_in becomes 0 after update — not yet past sell date, so only single decrease
        item = Item("Normal Item", 1, 10)
        item.update()
        assert item.sell_in == 0
        assert item.quality == 9

    def test_quality_degrades_twice_after_sell_date(self):
        item = Item("Normal Item", 0, 10)
        item.update()
        assert item.sell_in == -1
        assert item.quality == 8

    def test_quality_floor_after_sell_date(self):
        item = Item("Normal Item", 0, 1)
        item.update()
        assert item.quality == 0


class TestAgedBrie:
    def test_quality_increases_before_sell_date(self):
        item = AgedBrie(5, 20)
        item.update()
        assert item.sell_in == 4
        assert item.quality == 21

    def test_quality_capped_at_50(self):
        item = AgedBrie(5, 50)
        item.update()
        assert item.quality == 50

    def test_quality_increases_twice_after_sell_date(self):
        item = AgedBrie(0, 20)
        item.update()
        assert item.sell_in == -1
        assert item.quality == 22

    def test_quality_cap_after_sell_date(self):
        item = AgedBrie(0, 50)
        item.update()
        assert item.quality == 50

    def test_quality_capped_at_50_when_incrementing_twice_after_sell_date(self):
        # quality=49 would try to increment twice (→51) but must stop at 50
        item = AgedBrie(0, 49)
        item.update()
        assert item.quality == 50


class TestBackstagePasses:
    def test_quality_increases_by_1_far_from_concert(self):
        item = BackstagePasses(15, 20)
        item.update()
        assert item.sell_in == 14
        assert item.quality == 21

    def test_quality_capped_far_from_concert(self):
        item = BackstagePasses(15, 50)
        item.update()
        assert item.quality == 50

    def test_quality_increases_by_2_at_boundary_11_days(self):
        # sell_in=11: still in +1 zone (< 11 is false)
        item = BackstagePasses(11, 20)
        item.update()
        assert item.sell_in == 10
        assert item.quality == 21

    def test_quality_increases_by_2_within_10_days(self):
        # sell_in=10: enters +2 zone (< 11 is true)
        item = BackstagePasses(10, 20)
        item.update()
        assert item.sell_in == 9
        assert item.quality == 22

    def test_quality_capped_in_2x_zone(self):
        item = BackstagePasses(10, 49)
        item.update()
        assert item.quality == 50

    def test_quality_increases_by_2_at_boundary_6_days(self):
        # sell_in=6: still in +2 zone (< 6 is false)
        item = BackstagePasses(6, 20)
        item.update()
        assert item.sell_in == 5
        assert item.quality == 22

    def test_quality_increases_by_3_within_5_days(self):
        # sell_in=5: enters +3 zone (< 6 is true)
        item = BackstagePasses(5, 20)
        item.update()
        assert item.sell_in == 4
        assert item.quality == 23

    def test_quality_capped_near_concert(self):
        item = BackstagePasses(5, 49)
        item.update()
        assert item.quality == 50

    def test_quality_drops_to_zero_after_concert(self):
        item = BackstagePasses(0, 20)
        item.update()
        assert item.sell_in == -1
        assert item.quality == 0


class TestSulfuras:
    def test_never_changes(self):
        item = Sulfuras(10, 80)
        item.update()
        assert item.sell_in == 10
        assert item.quality == 80

    def test_never_changes_when_past_sell_date(self):
        item = Sulfuras(-1, 80)
        item.update()
        assert item.sell_in == -1
        assert item.quality == 80
