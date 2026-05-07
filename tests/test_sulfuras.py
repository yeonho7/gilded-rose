from items import Sulfuras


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
