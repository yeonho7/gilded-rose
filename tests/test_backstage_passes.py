from items import BackstagePasses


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

    def test_quality_increases_by_1_at_boundary_11_days(self):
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
