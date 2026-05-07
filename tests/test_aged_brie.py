from items import AgedBrie
from conftest import updated


class TestAgedBrie:
    def test_quality_increases_before_sell_date(self):
        assert updated(AgedBrie(5, 20)) == AgedBrie(4, 21)

    def test_quality_capped_at_50(self):
        assert updated(AgedBrie(5, 50)) == AgedBrie(4, 50)

    def test_quality_increases_twice_after_sell_date(self):
        assert updated(AgedBrie(0, 20)) == AgedBrie(-1, 22)

    def test_quality_cap_after_sell_date(self):
        assert updated(AgedBrie(0, 50)) == AgedBrie(-1, 50)

    def test_quality_capped_at_50_when_incrementing_twice_after_sell_date(self):
        # quality=49 would try to increment twice (→51) but must stop at 50
        assert updated(AgedBrie(0, 49)) == AgedBrie(-1, 50)
