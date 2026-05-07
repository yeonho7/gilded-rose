from items import AgedBrie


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
