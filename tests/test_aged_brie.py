from items import AgedBrie
from conftest import updated
from constants import MAX_QUALITY


class TestAgedBrie:
    def test_quality_increases_before_sell_date(self):
        assert updated(AgedBrie(5, 20)) == AgedBrie(4, 21)

    def test_quality_capped_at_max(self):
        assert updated(AgedBrie(5, MAX_QUALITY)) == AgedBrie(4, MAX_QUALITY)

    def test_quality_increases_twice_after_sell_date(self):
        assert updated(AgedBrie(0, 20)) == AgedBrie(-1, 22)

    def test_quality_cap_after_sell_date(self):
        assert updated(AgedBrie(0, MAX_QUALITY)) == AgedBrie(-1, MAX_QUALITY)

    def test_quality_capped_at_max_when_incrementing_twice_after_sell_date(self):
        # quality=MAX_QUALITY-1 would try to increment twice (→MAX_QUALITY+1) but must stop at MAX_QUALITY
        assert updated(AgedBrie(0, MAX_QUALITY - 1)) == AgedBrie(-1, MAX_QUALITY)
