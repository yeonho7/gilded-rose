from items import Item, AgedBrie, BackstagePasses, Sulfuras
from gilded_rose import GildedRose
from conftest import updated
from constants import MIN_QUALITY


class TestGildedRose:
    def test_update_quality_calls_update_on_all_items(self):
        items = [Item("a", 5, 10), AgedBrie(5, 10)]
        GildedRose(items).update_quality()
        assert items[0] == Item("a", 4, 9)
        assert items[1] == AgedBrie(4, 11)

    def test_empty_list_does_not_raise(self):
        GildedRose([]).update_quality()

    def test_all_item_types_updated_in_one_pass(self):
        normal = Item("Normal", 5, 10)
        brie = AgedBrie(5, 10)
        passes = BackstagePasses(15, 10)
        sulfuras = Sulfuras(5, 80)
        GildedRose([normal, brie, passes, sulfuras]).update_quality()
        assert normal == Item("Normal", 4, 9)
        assert brie == AgedBrie(4, 11)
        assert passes == BackstagePasses(14, 11)
        assert sulfuras == Sulfuras(5, 80)

    def test_multiple_days_simulation(self):
        # 콘서트가 3일 후인 패스: +3씩 증가 후 콘서트 당일에 0
        assert updated(BackstagePasses(3, 30), 4) == BackstagePasses(-1, MIN_QUALITY)

    def test_multiple_items_of_same_type_updated_independently(self):
        a = Item("Sword", 5, 20)
        b = Item("Shield", 3, 10)
        GildedRose([a, b]).update_quality()
        assert a == Item("Sword", 4, 19)
        assert b == Item("Shield", 2, 9)

    def test_multiple_updates_normal_item_degrades_correctly(self):
        # sell_in 경계를 지나며 4일간 두 배 감소로 전환되는지 확인
        assert updated(Item("Normal", 2, 10), 4) == Item("Normal", -2, 4)

    def test_multiple_updates_aged_brie_increases_then_doubles(self):
        # sell_in 경계를 지나며 3일간 두 배 증가로 전환되는지 확인
        assert updated(AgedBrie(1, 20), 3) == AgedBrie(-2, 25)
