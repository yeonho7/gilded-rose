from items import BackstagePasses
from conftest import updated


class TestBackstagePasses:
    def test_quality_increases_by_1_far_from_concert(self):
        assert updated(BackstagePasses(15, 20)) == BackstagePasses(14, 21)

    def test_quality_capped_far_from_concert(self):
        assert updated(BackstagePasses(15, 50)) == BackstagePasses(14, 50)

    def test_quality_increases_by_1_at_boundary_11_days(self):
        # sell_in=11: still in +1 zone (< 11 is false)
        assert updated(BackstagePasses(11, 20)) == BackstagePasses(10, 21)

    def test_quality_increases_by_2_within_10_days(self):
        # sell_in=10: enters +2 zone (< 11 is true)
        assert updated(BackstagePasses(10, 20)) == BackstagePasses(9, 22)

    def test_quality_capped_in_2x_zone(self):
        assert updated(BackstagePasses(10, 49)) == BackstagePasses(9, 50)

    def test_quality_increases_by_2_at_boundary_6_days(self):
        # sell_in=6: still in +2 zone (< 6 is false)
        assert updated(BackstagePasses(6, 20)) == BackstagePasses(5, 22)

    def test_quality_increases_by_3_within_5_days(self):
        # sell_in=5: enters +3 zone (< 6 is true)
        assert updated(BackstagePasses(5, 20)) == BackstagePasses(4, 23)

    def test_quality_capped_near_concert(self):
        assert updated(BackstagePasses(5, 49)) == BackstagePasses(4, 50)

    def test_quality_drops_to_zero_after_concert(self):
        assert updated(BackstagePasses(0, 20)) == BackstagePasses(-1, 0)
