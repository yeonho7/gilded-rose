import pytest
from items import Item, AgedBrie, BackstagePasses, Sulfuras


class TestItemValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            Item("Normal", 5, -1)

    def test_quality_exceeding_50_raises(self):
        with pytest.raises(ValueError, match="quality cannot exceed 50"):
            Item("Normal", 5, 51)

    def test_empty_name_raises(self):
        with pytest.raises(ValueError, match="name must not be empty"):
            Item("", 5, 10)

    def test_none_name_raises(self):
        with pytest.raises(ValueError, match="name must not be empty"):
            Item(None, 5, 10)

    def test_boundary_quality_0_is_valid(self):
        item = Item("Normal", 5, 0)
        assert item.quality == 0

    def test_boundary_quality_50_is_valid(self):
        item = Item("Normal", 5, 50)
        assert item.quality == 50


class TestAgedBrieValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            AgedBrie(5, -1)

    def test_quality_exceeding_50_raises(self):
        with pytest.raises(ValueError, match="quality cannot exceed 50"):
            AgedBrie(5, 51)


class TestBackstagePassesValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            BackstagePasses(5, -1)

    def test_quality_exceeding_50_raises(self):
        with pytest.raises(ValueError, match="quality cannot exceed 50"):
            BackstagePasses(5, 51)


class TestSulfurasValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            Sulfuras(5, -1)

    def test_quality_80_is_valid(self):
        item = Sulfuras(10, 80)
        assert item.quality == 80

    def test_quality_above_50_is_valid(self):
        # Sulfuras는 MAX_QUALITY 상한 없음
        item = Sulfuras(10, 51)
        assert item.quality == 51
