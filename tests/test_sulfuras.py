from items import Sulfuras
from conftest import updated


class TestSulfuras:
    def test_never_changes(self):
        assert updated(Sulfuras(10, 80)) == Sulfuras(10, 80)

    def test_never_changes_when_past_sell_date(self):
        assert updated(Sulfuras(-1, 80)) == Sulfuras(-1, 80)
