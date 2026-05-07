from items import Item


class TestItem:
    def test_repr(self):
        assert repr(Item("Normal Item", 5, 10)) == "Normal Item, 5, 10"

    def test_quality_decreases_before_sell_date(self):
        item = Item("Normal Item", 5, 10)
        item.update()
        assert item == Item("Normal Item", 4, 9)

    def test_quality_floor_is_zero(self):
        item = Item("Normal Item", 5, 0)
        item.update()
        assert item == Item("Normal Item", 4, 0)

    def test_sell_in_1_decreases_quality_once(self):
        # sell_in becomes 0 after update — not yet past sell date, so only single decrease
        item = Item("Normal Item", 1, 10)
        item.update()
        assert item == Item("Normal Item", 0, 9)

    def test_quality_degrades_twice_after_sell_date(self):
        item = Item("Normal Item", 0, 10)
        item.update()
        assert item == Item("Normal Item", -1, 8)

    def test_quality_floor_after_sell_date(self):
        item = Item("Normal Item", 0, 1)
        item.update()
        assert item == Item("Normal Item", -1, 0)

    def test_eq_returns_not_implemented_for_non_item(self):
        assert Item("Normal Item", 5, 10).__eq__("not an item") is NotImplemented
