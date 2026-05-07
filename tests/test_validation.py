import pytest
from items import Item, AgedBrie, BackstagePasses, Sulfuras
from constants import MAX_QUALITY, MIN_QUALITY


class TestItemValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            Item("Normal", 5, -1)

    def test_quality_exceeding_max_raises(self):
        with pytest.raises(ValueError, match=f"quality cannot exceed {MAX_QUALITY}"):
            Item("Normal", 5, MAX_QUALITY + 1)

    def test_empty_name_raises(self):
        with pytest.raises(ValueError, match="name must not be empty"):
            Item("", 5, 10)

    def test_none_name_raises(self):
        with pytest.raises(ValueError, match="name must not be empty"):
            Item(None, 5, 10)

    def test_boundary_quality_min_is_valid(self):
        item = Item("Normal", 5, MIN_QUALITY)
        assert item.quality == MIN_QUALITY

    def test_boundary_quality_max_is_valid(self):
        item = Item("Normal", 5, MAX_QUALITY)
        assert item.quality == MAX_QUALITY


class TestAgedBrieValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            AgedBrie(5, -1)

    def test_quality_exceeding_max_raises(self):
        with pytest.raises(ValueError, match=f"quality cannot exceed {MAX_QUALITY}"):
            AgedBrie(5, MAX_QUALITY + 1)


class TestBackstagePassesValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            BackstagePasses(5, -1)

    def test_quality_exceeding_max_raises(self):
        with pytest.raises(ValueError, match=f"quality cannot exceed {MAX_QUALITY}"):
            BackstagePasses(5, MAX_QUALITY + 1)


class TestSulfurasValidation:
    def test_negative_quality_raises(self):
        with pytest.raises(ValueError, match="quality cannot be negative"):
            Sulfuras(5, -1)

    def test_quality_80_is_valid(self):
        item = Sulfuras(10, 80)
        assert item.quality == 80

    def test_quality_above_max_is_valid(self):
        # Sulfuras는 MAX_QUALITY 상한 없음
        item = Sulfuras(10, 51)
        assert item.quality == 51
